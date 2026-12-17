FROM mysql:8.0
ENV MYSQL_DATABASE=MBTAdb
COPY MBTA.sql /docker-entrypoint-initdb.d/
EXPOSE 3306
