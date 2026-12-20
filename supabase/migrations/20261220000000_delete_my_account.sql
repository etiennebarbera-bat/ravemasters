-- Suppression de compte depuis l'appli (exigée par Google Play et l'App Store).
-- À exécuter une fois dans Supabase : SQL Editor > New query > coller ce fichier > Run.
--
-- Le joueur connecté appelle supabase.rpc('delete_my_account') : la fonction efface
-- sa progression, son profil puis son compte de connexion. La photo de profil
-- (bucket "avatars") est effacée par l'appli juste avant, via l'API Storage,
-- car Supabase interdit de supprimer des fichiers Storage en SQL.

create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  uid uuid := auth.uid();
begin
  if uid is null then
    raise exception 'Non connecté';
  end if;

  delete from public.player_state where user_id = uid;
  delete from public.profiles where id = uid;
  delete from auth.users where id = uid;
end;
$$;

revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
