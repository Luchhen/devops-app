# 1. Start from nginx that runs as a normal user (not root)
FROM nginxinc/nginx-unprivileged:1.29-alpine

# 2. Default backend address (changed by Kubernetes later)
ENV BACKEND_URL=http://backend:5000

# 3. Copy the nginx config and the web page
COPY default.conf.template /etc/nginx/templates/default.conf.template
COPY index.html /usr/share/nginx/html/index.html

# 4. nginx listens on port 8080
EXPOSE 8080
