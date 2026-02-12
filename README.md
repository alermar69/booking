git config user.name "Александр Майоров"
git config user.email "alermar17@gmail.com"

docker network create myNetwork

docker run --name booking_db \
-p 6432:5432 \
-e POSTGRES_USER=postgres \
-e POSTGRES_PASSWORD=032969 \
-e POSTGRES_DB=booking \
--network=myNetwork \
--volume pg-booking-data:/var/lib/postgresql/data \
-d postgres:16

docker run --name booking_cache \
-p 7379:6379 \
--network=myNetwork \
-d redis:7.4

docker run --name booking_back \
-p 7777:8000 \
--network=myNetwork \
booking_image

docker run --name booking_celery_worker \
--network=myNetwork \
booking_image \
celery --app=src.tasks.celery_app:celery_instance worker -l INFO

docker run --name booking_celery_beat \
--network=myNetwork \
booking_image \
celery --app=src.tasks.celery_app:celery_instance worker -l INFO -B

docker build -t booking_image .

docker run --name booking_nginx \
--volume ./nginx.conf:/etc/nginx/nginx.conf \
--network=myNetwork \
-d -p 80:80 nginx

docker run --name booking_nginx \
--volume ./nginx.conf:/etc/nginx/nginx.conf \
--volume /etc/ssl:/etc/ssl \
--volume /var/lib/ssl:/var/lib/ssl \
--network=myNetwork \
-d -p 80:80 -p 443:443 nginx

docker run -d --name gitlab-runner --restart always \
-v /srv/gitlab-runner/config:/etc/gitlab-runner \
-v /var/run/docker.sock:/var/run/docker.sock \
gitlab/gitlab-runner:alpine

docker run --rm -it -v /srv/gitlab-runner/config:/etc/gitlab-runner gitlab/gitlab-runner:alpine register

volumes = ["/var/run/docker.sock:/var/run/docker.sock", "/cache"]