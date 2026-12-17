// Minimal REST front-end: GET /consumer starts a Kafka consumer on the topic
// and logs each vehicle coordinate as it arrives.
const express = require('express');
const consumer = require('./myconsumer');

const TOPIC = process.env.KAFKA_TOPIC || 'vehicle_coordinates';
const app = express();
app.use(express.json());

app.get('/', (req, res) => {
  res.send(`
    <html>
      <h1>Kafka vehicle coordinates</h1>
      <form action="/consumer" method="get">
        <input type="submit" value="Start consuming ${TOPIC}"/>
      </form>
    </html>`);
});

app.get('/consumer', (req, res) => {
  consumer.myconsumer({ topic: TOPIC });
  res.send('Consumer started on topic: ' + TOPIC + ' (see server logs)');
});

app.listen(5000, () => console.log('Listening on 5000'));
