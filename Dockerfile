# Site estático do Grupo Aventus servido pelo nginx (o Railway define a porta em $PORT)
FROM nginx:1.27-alpine
ENV PORT=8080
COPY nginx.conf.template /etc/nginx/templates/default.conf.template
COPY public/ /usr/share/nginx/html/
EXPOSE 8080
