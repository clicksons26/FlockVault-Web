-- Additive record category: keep family inventory outside farm bird/pen/egg reports.
-- Reuse existing member-read, manager-write row security and complete farm backup.
ALTER TABLE public.farm_records
  ADD CONSTRAINT farm_records_record_type_phase616_check CHECK (
    record_type IN ('bird','pen','egg','breeding','hatch','loss','sale','expense','feed','health','broody','chore','photo','family_flock')
  ) NOT VALID;
ALTER TABLE public.farm_records VALIDATE CONSTRAINT farm_records_record_type_phase616_check;
ALTER TABLE public.farm_records DROP CONSTRAINT farm_records_record_type_check;
ALTER TABLE public.farm_records RENAME CONSTRAINT farm_records_record_type_phase616_check TO farm_records_record_type_check;
CREATE UNIQUE INDEX IF NOT EXISTS fv616_active_pair_pen ON public.farm_records(farm_id, (payload->>'pen_id')) WHERE record_type='family_flock' AND payload->>'kind'='pair' AND coalesce(payload->>'ended_at','')='' AND coalesce(payload->>'voided','false')<>'true';
CREATE UNIQUE INDEX IF NOT EXISTS fv616_active_pair_male ON public.farm_records(farm_id, (payload->>'male_id')) WHERE record_type='family_flock' AND payload->>'kind'='pair' AND coalesce(payload->>'ended_at','')='' AND coalesce(payload->>'voided','false')<>'true';
CREATE UNIQUE INDEX IF NOT EXISTS fv616_active_pair_hen ON public.farm_records(farm_id, (payload->>'hen_id')) WHERE record_type='family_flock' AND payload->>'kind'='pair' AND coalesce(payload->>'ended_at','')='' AND coalesce(payload->>'voided','false')<>'true';
