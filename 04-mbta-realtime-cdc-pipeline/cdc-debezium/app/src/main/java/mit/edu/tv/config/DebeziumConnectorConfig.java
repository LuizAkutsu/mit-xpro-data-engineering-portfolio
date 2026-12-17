package mit.edu.tv.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.io.File;

/**
 * Embedded Debezium MySQL connector. Reads the MySQL binlog of MBTAdb and emits one
 * change event per INSERT/UPDATE/DELETE. Connection settings come from env vars.
 */
@Configuration
public class DebeziumConnectorConfig {

    private static String env(String key, String fallback) {
        String value = System.getenv(key);
        return (value == null || value.isEmpty()) ? fallback : value;
    }

    @Bean
    public io.debezium.config.Configuration mbtaConnector() {
        String stateDir = new File(System.getProperty("user.dir")).getAbsolutePath();

        return io.debezium.config.Configuration.create()
            .with("name", "mbta-mysql-connector")
            .with("connector.class", "io.debezium.connector.mysql.MySqlConnector")
            .with("offset.storage", "org.apache.kafka.connect.storage.FileOffsetBackingStore")
            .with("offset.storage.file.filename", stateDir + "/mbta-offset.dat")
            .with("offset.flush.interval.ms", "60000")
            .with("database.hostname", env("MYSQL_HOST", "mysqlserver"))
            .with("database.port", env("MYSQL_PORT", "3306"))
            .with("database.user", env("MYSQL_USER", "root"))
            .with("database.password", env("MYSQL_PASSWORD", ""))
            .with("database.dbname", "MBTAdb")
            .with("database.include.list", "MBTAdb")
            .with("include.schema.changes", "false")
            .with("database.allowPublicKeyRetrieval", "true")
            .with("database.server.id", "10181")
            .with("database.server.name", "mbta")
            .with("database.history", "io.debezium.relational.history.FileDatabaseHistory")
            .with("database.history.file.filename", stateDir + "/mbta-history.dat")
            .build();
    }
}
