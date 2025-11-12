# MapReduce with gRPC - Word Count Application

This is a distributed MapReduce implementation using gRPC and Python for counting words in text files.

## Architecture

- **Master/Coordinator**: Distributes tasks to workers and aggregates results
- **Workers**: Execute Map and Reduce tasks via gRPC
- **Client**: Reads input files and orchestrates the MapReduce job

## Files

- `mapreduce.proto` - gRPC service definitions
- `master.py` - Master/Coordinator implementation
- `worker.py` - Worker service implementation
- `client.py` - Client application
- `sample_data/` - Sample text files for testing
- `start_workers.bat` - Helper script to start multiple workers
- `run_test.bat` - Complete test script

## Setup

1. Install dependencies:
```bash
pip install grpcio grpcio-tools
```

2. Generate gRPC code from proto file:
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. mapreduce.proto
```

## Running the Application

### Method 1: Automated Test (Windows)

Simply run:
```bash
run_test.bat
```

This will:
- Start 3 workers automatically
- Run the MapReduce job
- Save results to `results.txt`
- Clean up workers when done

### Method 2: Manual Steps

1. **Start Workers** (in separate terminals):
```bash
python worker.py --port 50051 --id worker-1
python worker.py --port 50052 --id worker-2
python worker.py --port 50053 --id worker-3
```

2. **Run the MapReduce Job**:
```bash
python client.py --input sample_data --chunk-size 50 --output results.txt --top 15
```

## Client Options

```bash
python client.py [OPTIONS]

Options:
  --input DIR          Input directory with .txt files (default: sample_data)
  --chunk-size N       Words per chunk (default: 1000)
  --workers ADDRS      Comma-separated worker addresses (default: localhost:50051,localhost:50052,localhost:50053)
  --output FILE        Output file for results (default: results.txt)
  --top N              Show top N words (default: 20)
```

## How It Works

1. **Client** reads input files and splits them into chunks
2. **Master** distributes chunks to workers using round-robin
3. **Workers** execute **Map** tasks: count words in each chunk
4. **Master** collects intermediate results (word -> [counts])
5. **Workers** execute **Reduce** tasks: sum counts for each word
6. **Master** returns final results to client
7. **Client** displays and saves results

## Example Output

```
TOP 15 MOST FREQUENT WORDS
======================================================================
  1. the                 :     15
  2. and                 :     12
  3. to                  :     10
  4. of                  :      8
  5. a                   :      7
...

PERFORMANCE SUMMARY
======================================================================
Total execution time: 0.45 seconds
Total unique words: 156
Total word count: 432
Words per second: 960.00
Number of workers: 3
Number of chunks: 8
```

## Performance Testing

To compare single vs multi-worker performance:

**Single Worker:**
```bash
python client.py --workers localhost:50051
```

**Multiple Workers:**
```bash
python client.py --workers localhost:50051,localhost:50052,localhost:50053
```

Compare the execution times in the performance summary!

## Next Steps

- Phase 3: Run on single machine and measure performance
- Phase 4: Containerize with Docker and run distributed
- Phase 5: Compare and analyze results

