"""
Worker 2: Prime Number Finder Service
Finds all prime numbers in a given range
"""
import grpc
from concurrent import futures
import time
import logging
import argparse
import parallel_services_pb2
import parallel_services_pb2_grpc

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class PrimeNumberService(parallel_services_pb2_grpc.PrimeNumberServiceServicer):
    def __init__(self, worker_id: str):
        self.worker_id = worker_id
        logger.info(f"[{self.worker_id}] Prime Number Service initialized")
    
    def is_prime(self, n):
        """Check if a number is prime"""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def FindPrimes(self, request, context):
        """
        Find all prime numbers in the range [start, end]
        """
        # Record when we received the request (use same time reference as client)
        time_received = int(time.time() * 1000)  # milliseconds
        
        logger.info(f"[{self.worker_id}] Received request: Find primes from {request.start} to {request.end}")
        
        try:
            # Use perf_counter for high-precision execution timing
            start_time = time.perf_counter()
            
            # Find prime numbers
            primes = []
            for num in range(request.start, request.end + 1):
                if self.is_prime(num):
                    primes.append(num)
            
            end_time = time.perf_counter()
            # Convert to milliseconds with higher precision
            execution_time_ms = (end_time - start_time) * 1000
            time_completed = int(time.time() * 1000)
            
            logger.info(f"[{self.worker_id}] Found {len(primes)} primes in {execution_time_ms:.2f}ms")
            
            return parallel_services_pb2.PrimeNumberResponse(
                primes=primes,
                count=len(primes),
                time_sent=request.time_sent,
                time_received=time_received,
                time_completed=time_completed,
                execution_time_ms=execution_time_ms,
                success=True,
                error_message=""
            )
            
        except Exception as e:
            logger.error(f"[{self.worker_id}] Error: {e}")
            return parallel_services_pb2.PrimeNumberResponse(
                primes=[],
                count=0,
                time_sent=request.time_sent,
                time_received=time_received,
                time_completed=int(time.time() * 1000),
                execution_time_ms=0,
                success=False,
                error_message=str(e)
            )


def serve(port: int, worker_id: str):
    """Start the Prime Number service server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    parallel_services_pb2_grpc.add_PrimeNumberServiceServicer_to_server(
        PrimeNumberService(worker_id), server
    )
    
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    
    logger.info(f"[{worker_id}] Prime Number Service started on port {port}")
    logger.info("Waiting for requests...")
    
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logger.info(f"[{worker_id}] Shutting down...")
        server.stop(0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Prime Number Service Worker')
    parser.add_argument('--port', type=int, required=True, help='Port to listen on')
    parser.add_argument('--id', type=str, required=True, help='Worker ID')
    
    args = parser.parse_args()
    
    serve(args.port, args.id)

