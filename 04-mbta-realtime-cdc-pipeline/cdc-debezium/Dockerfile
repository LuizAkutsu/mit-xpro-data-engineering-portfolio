FROM maven:3.8-openjdk-11 AS build
WORKDIR /build
COPY app /build
RUN mvn -q -DskipTests clean package

FROM openjdk:11-jre-slim
WORKDIR /app
COPY --from=build /build/target/*.jar /app/app.jar
CMD ["java", "-jar", "/app/app.jar"]
