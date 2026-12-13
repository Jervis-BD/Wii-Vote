FROM httpd:2.4-alpine

COPY ./src/ /usr/local/apache2/htdocs/

# Set ServerName to suppress warnings
RUN echo "ServerName localhost" >> /usr/local/apache2/conf/httpd.conf