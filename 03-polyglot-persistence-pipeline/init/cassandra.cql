CREATE KEYSPACE IF NOT EXISTS stamps
  WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};
CREATE TABLE IF NOT EXISTS stamps.posts (id text PRIMARY KEY, stamp text);
INSERT INTO stamps.posts (id, stamp) VALUES ('maxTimeStamp', '');
