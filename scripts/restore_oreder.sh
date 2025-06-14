C:\Users\AR Store\Desktop\PPD\project (main)
λ docker ps
CONTAINER ID   IMAGE           COMMAND                  CREATED       STATUS          PORTS                NAMES
efa3be7256ab   project-nginx   "/docker-entrypoint.…"   8 hours ago   Up 17 minutes   0.0.0.0:80->80/tcp   project-nginx-1
493eeb817057   postgres:17.2   "docker-entrypoint.s…"   8 hours ago   Up 17 minutes   5432/tcp             project-pgdb-1

C:\Users\AR Store\Desktop\PPD\project (main)
λ docker cp postgres_2025-06-14_00-57-59.dump project-pgdb-1:/tmp/
Successfully copied 186kB to project-pgdb-1:/tmp/



C:\Users\AR Store\Desktop\PPD\project (main)
λ docker-compose exec pgdb bash -c "pg_restore -U postgres -d postgres -c /tmp/postgres_2025-06-14_00-57-59.dump"