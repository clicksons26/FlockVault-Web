-- Synthetic test: additive migration must leave every pre-existing row untouched.
begin;
do $$ begin
 if exists(select * from public.farm_records except select * from synthetic_qa_only.before_records)
 or exists(select * from synthetic_qa_only.before_records except select * from public.farm_records) then
   raise exception 'Existing farm records changed during additive migration';
 end if;
 if exists(select 1 from public.fv_sales_catalog) or exists(select 1 from public.fv_sales_customers)
 or exists(select 1 from public.fv_sales_reservations) or exists(select 1 from public.fv_sales_payment_events) then
   raise exception 'Migration created unintended data';
 end if;
end $$;
set local role authenticated;
select set_config('request.jwt.claims','{"sub":"00000000-0000-4000-8000-000000000014","role":"authenticated"}',true);
select public.flockvault_void_sale('00000000-0000-4000-8000-000000000004','00000000-0000-4000-8000-000000000094');
do $$ begin
 if not exists(select 1 from public.farm_records where id='00000000-0000-4000-8000-000000000094' and payload->>'voided'='true' and payload->>'amount_cents'='1200') then
  raise exception 'Legacy direct sale void no longer works';
 end if;
end $$;
rollback;
