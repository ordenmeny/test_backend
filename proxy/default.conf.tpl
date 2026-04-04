server {
    listen 80;
    server_name localhost;

    charset utf-8;

    client_body_timeout    10s;
    client_header_timeout  10s;
    send_timeout           10s;

    proxy_read_timeout     300;
    proxy_connect_timeout  300;
    proxy_send_timeout     300;

    client_body_buffer_size       128k;
    client_header_buffer_size     1k;
    large_client_header_buffers   4 4k;

    location / {
        proxy_pass         http://${APP_HOST}:${APP_PORT};

        proxy_http_version 1.1;

        proxy_set_header   Host              $host;
        proxy_set_header   X-Real-IP         $remote_addr;
        proxy_set_header   X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header   X-Forwarded-Proto $scheme;

        proxy_set_header   Upgrade           $http_upgrade;
        proxy_set_header   Connection        "upgrade";

        client_max_body_size 40M;
    }

    error_page 500 502 503 504 /50x.html;
    location = /50x.html {
        root /usr/share/nginx/html;
    }
}