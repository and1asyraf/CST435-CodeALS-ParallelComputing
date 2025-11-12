# Parallel Computing with gRPC and Docker

A distributed parallel computing implementation using gRPC and Docker, featuring 3 different services running in separate containers.

## Overview

This project demonstrates **heterogeneous parallel computing** where each container performs a **different task**:
- **Service 1**: Hello World Repeater (Port 50051)
- **Service 2**: Prime Number Finder (Port 50052)
- **Service 3**: String Reverser (Port 50053)

Each service includes comprehensive timing metrics: `time_sent`, `time_received`, `execution_time`, `round_trip_time`, and `network_overhead`.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Client (parallel_client.py)              │
│                                                             │
│  Calls 3 different services in parallel computing setup    │
└─────────────────────────────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Container 1  │  │ Container 2  │  │ Container 3  │
│ Hello World  │  │ Prime Finder │  │   Reverse   │
│ Port 50051   │  │ Port 50052   │  │ Port 50053  │
└──────────────┘  └──────────────┘  └──────────────┘
```

## Project Structure

### Core Application Files
- `parallel_services.proto` - gRPC service definitions for all 3 services
- `parallel_services_pb2.py` - Generated Protocol Buffers code
- `parallel_services_pb2_grpc.py` - Generated gRPC stubs
- `worker_helloworld.py` - Hello World service implementation
- `worker_prime.py` - Prime Number Finder service implementation
- `worker_reverse.py` - String Reverser service implementation
- `parallel_client.py` - Client that calls all 3 services with timing metrics
- `test_parallel_local.py` - Automated test script for local testing

### Docker Files
- `Dockerfile.helloworld` - Container image for Hello World service
- `Dockerfile.prime` - Container image for Prime Number service
- `Dockerfile.reverse` - Container image for String Reverse service
- `docker-compose-parallel.yml` - Orchestrates all 3 containers

### Documentation
- `HOW_TO_RUN_PARALLEL.txt` - Complete instructions
- `PARALLEL_COMPUTING_COMPLETE.txt` - Project summary
- `QUICK_START_PARALLEL.txt` - Quick reference guide
- `FINAL_PROJECT_STATUS.txt` - Final project status
- `REDESIGN_PLAN.txt` - Design rationale

## Prerequisites

- Python 3.12+
- Docker Desktop (for containerized deployment)
- pip

## Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Generate gRPC code from proto file:**
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. parallel_services.proto
```

## Running the Application

### Method 1: Automated Local Test (Easiest) ⭐

```bash
python test_parallel_local.py
```

This will:
- Start all 3 services automatically
- Run the parallel client
- Display performance comparison
- Clean up services when done

### Method 2: Docker Containers (Distributed)

1. **Start all containers:**
```bash
docker-compose -f docker-compose-parallel.yml up -d
```

2. **Wait 3-5 seconds for containers to initialize**

3. **Run the client:**
```bash
python parallel_client.py
```

4. **Stop containers:**
```bash
docker-compose -f docker-compose-parallel.yml down
```

### Method 3: Manual Local (More Control)

Open 4 separate terminals:

**Terminal 1 - Hello World Service:**
```bash
python worker_helloworld.py --port 50051 --id hello-1
```

**Terminal 2 - Prime Number Service:**
```bash
python worker_prime.py --port 50052 --id prime-1
```

**Terminal 3 - String Reverse Service:**
```bash
python worker_reverse.py --port 50053 --id reverse-1
```

**Terminal 4 - Run Client:**
```bash
python parallel_client.py
```

## Client Options

```bash
python parallel_client.py [OPTIONS]

Options:
  --hello-addr ADDR      Hello World service address (default: localhost:50051)
  --prime-addr ADDR      Prime Number service address (default: localhost:50052)
  --reverse-addr ADDR   String Reverse service address (default: localhost:50053)
  --hello-reps N         Hello World repetitions (default: 100)
  --prime-start N        Prime range start (default: 1)
  --prime-end N          Prime range end (default: 10000)
  --reverse-text TEXT    Text to reverse (default: "Parallel Computing...")
  --reverse-reps N       String reverse repetitions (default: 1000)
```

## Services Description

### Service 1: Hello World Repeater
- **Port**: 50051
- **Task**: Prints "Hello World" N times
- **Performance**: ~1 ms execution time
- **Type**: Simple iteration task

### Service 2: Prime Number Finder
- **Port**: 50052
- **Task**: Finds all prime numbers in range [start, end]
- **Performance**: ~30 ms execution time (CPU-intensive!)
- **Type**: Computational task
- **Example**: Finds 1,229 primes from 1 to 10,000

### Service 3: String Reverser
- **Port**: 50053
- **Task**: Reverses a string N times
- **Performance**: ~1 ms execution time
- **Type**: String manipulation task

## Timing Metrics

Each service captures comprehensive timing metrics:

- **time_sent** - Timestamp when client sends request (milliseconds)
- **time_received** - Timestamp when server receives request
- **time_completed** - Timestamp when server finishes processing
- **execution_time** - How long the service took to execute (server-side)
- **round_trip_time** - Total time from send to receive (client perspective)
- **network_overhead** - Estimated network latency (round_trip - execution)

## Example Output

```
======================================================================
PARALLEL COMPUTING - 3 DIFFERENT SERVICES
======================================================================

Calling 3 different services in parallel computing setup:
1. Hello World Service  (localhost:50051)
2. Prime Number Service (localhost:50052)
3. String Reverse Service (localhost:50053)

======================================================================
SERVICE 1: HELLO WORLD
======================================================================
Sending request: Say Hello World 100 times
Time Sent: 1762282303257 ms

Response received!
Result: Completed 100 Hello World iterations
Count: 100

----------------------------------------------------------------------
TIMING METRICS:
----------------------------------------------------------------------
Time Sent (Client):              1762282303257 ms
Time Received (Server):         1762282303616 ms
Time Completed (Server):        1762282303617 ms
Time Received (Client):         1762282303624 ms

Server Execution Time:           1.00 ms
Round Trip Time:                 367.00 ms
Network Overhead (estimated):    366.00 ms
Success: True

======================================================================
PERFORMANCE COMPARISON - ALL 3 SERVICES
======================================================================

Service              Execution (ms)  Round Trip (ms)    Network OH (ms)
------------------------------------------------------------------------
Hello World          1.00            367.00             366.00         
Prime Finder         31.61           417.00             385.39         
String Reverser      1.01            58.00              56.99          

======================================================================
ANALYSIS:
======================================================================
Fastest Service: Hello World (1.00 ms)
Slowest Service: Prime Finder (31.61 ms)

Average Execution Time: 11.21 ms
Average Round Trip Time: 280.67 ms
Average Network Overhead: 269.46 ms
```

## Performance Insights

- **Prime Finder is 30× slower** than other services because finding primes is CPU-intensive
- **Network overhead** often exceeds execution time, showing the importance of timing metrics
- **Different workloads** demonstrate varying performance characteristics
- **Parallel execution** allows independent scaling of each service

## Key Features

✅ **Heterogeneous Parallel Computing** - Each service does a different task  
✅ **Comprehensive Timing Metrics** - Complete performance analysis  
✅ **Docker Containerization** - Isolated execution environments  
✅ **gRPC Communication** - Efficient binary protocol  
✅ **Production-Ready Code** - Error handling, logging, clean architecture  

## Troubleshooting

**Problem**: "Connection refused"  
**Solution**: Make sure services are running first. Wait 3-5 seconds after starting.

**Problem**: "ModuleNotFoundError: No module named 'parallel_services_pb2'"  
**Solution**: Generate gRPC code:
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. parallel_services.proto
```

**Problem**: Docker containers won't start  
**Solution**: Make sure Docker Desktop is running. Try rebuilding:
```bash
docker-compose -f docker-compose-parallel.yml build --no-cache
docker-compose -f docker-compose-parallel.yml up -d
```

## Differences from MapReduce

This project implements **parallel computing** (heterogeneous tasks), not MapReduce (homogeneous tasks):

- **MapReduce**: All workers do the same task on different data
- **Parallel Computing**: Each worker does a different task (this project)

## Requirements

See `requirements.txt` for full dependency list:
- grpcio
- grpcio-tools
- protobuf

## License

This project is for educational purposes as part of a Parallel Computing course.

## Author

Created for CST435 - Parallel Computing assignment demonstrating gRPC and Docker for distributed parallel computing.
