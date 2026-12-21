-- Enable only after LIVE API, database and frontend tests pass.
select cron.schedule('fv-scheduled-pilot-live','* * * * *','select public.fv_pilot_tick();');
