package mit.edu.tv.listener;

import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoClients;
import com.mongodb.client.MongoCollection;
import org.bson.Document;

/** MongoDB sink: stores every Debezium change event as a document in mbta.bus_changes. */
public class MongoDB implements AutoCloseable {

    private final MongoClient client;
    private final MongoCollection<Document> changes;

    public MongoDB() {
        String uri = System.getenv().getOrDefault("MONGO_URI", "mongodb://some-mongo:27017");
        this.client = MongoClients.create(uri);
        this.changes = client.getDatabase("mbta").getCollection("bus_changes");
    }

    public void insertRecord(String key, String value) {
        Document doc = new Document("key", key)
            .append("value", value)
            .append("captured_at", new java.util.Date());
        changes.insertOne(doc);
    }

    @Override
    public void close() {
        client.close();
    }
}
