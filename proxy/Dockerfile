FROM nginx

COPY proxy/default.conf.tpl /etc/nginx/default.conf.tpl
COPY proxy/uwsgi_params /etc/nginx/uwsgi_params
COPY proxy/run_nginx.sh /run_nginx.sh

ENV LISTEN_PORT=8000
ENV APP_HOST=app
ENV APP_PORT=9000

RUN chmod +x /run_nginx.sh

CMD ["/run_nginx.sh"]