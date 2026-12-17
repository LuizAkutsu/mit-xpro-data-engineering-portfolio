# 07 · Parallel Computing with Dask & Socket Streaming

Benchmarks of **Dask** against NumPy and pandas on chunked, partitioned workloads, plus a minimal TCP **streaming** server/client that frames messages so they survive TCP fragmentation.

## Part 1: when does parallelism pay off? ([`dask_vs_numpy_pandas.ipynb`](dask_vs_numpy_pandas.ipynb))

| Experiment | Result |
|---|---|
| 2,000 × 2,000 array split into 64 chunks (250 × 250): mean per chunk | NumPy **1.3 s** wall vs. Dask **5.4 s** wall (Dask used 24.8 s of CPU across cores) |
| ~25M-row dataframe (salary dataset replicated 5,000×), max of `Salary` with 2 partitions | pandas **2.0 s** vs. Dask **2.6 s** |

**Takeaway:** on data that already fits in memory, Dask's scheduling and task-graph overhead outweighs the parallel speed-up. Dask pays off when data exceeds RAM, when computations are I/O-bound or can be pushed down to partitions, or when work is spread across a cluster. The notebook also renders the task graph (`.visualize()`) to show how partial sums are scheduled and aggregated.

## Part 2: framed socket streaming ([`streaming/`](streaming))

- `streamServer.py` pushes events with a fixed 10-character length header.
- `streamClient.py` reads deliberately tiny 16-byte chunks and reassembles complete messages from the header, which is the core idea behind message framing in Kafka-style protocols.

```bash
python streaming/streamServer.py        # terminal 1
python streaming/streamClient.py        # terminal 2
```

## Stack

Python · Dask (array, dataframe, delayed) · NumPy · pandas · Graphviz · TCP sockets

## Run it

```bash
pip install -r requirements.txt
jupyter notebook dask_vs_numpy_pandas.ipynb
```

## Notes

- Built during the MIT xPRO Data Engineering program (Module 22: parallel computing and streaming).
- Timings are from the original run on a laptop and will vary by hardware.
