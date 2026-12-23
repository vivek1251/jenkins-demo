FROM nginx:latest

RUN echo '<h1>Hello from Jenkins CI/CD!</h1>' > /usr/share/nginx/html/index.html

EXPOSE 80
