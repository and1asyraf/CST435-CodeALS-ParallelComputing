"""
Worker 3: String Reverser Service
Reverses a string N times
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


class StringReverseService(parallel_services_pb2_grpc.StringReverseServiceServicer):
    def __init__(self, worker_id: str):
        self.worker_id = worker_id
        logger.info(f"[{self.worker_id}] String Reverse Service initialized")
    
    def ReverseString(self, request, context):
        """
        Reverse a string N times
        """
        # Record when we received the request (use same time reference as client)
        time_received = int(time.time() * 1000)  # milliseconds
        
        logger.info(f"[{self.worker_id}] Received request: Reverse '{request.text}' {request.repetitions} times")
        
        try:
            # Use perf_counter for high-precision execution timing
            start_time = time.perf_counter()
            
            # Reverse the string N times
            result = request.text
            for i in range(request.repetitions):
                result = result[::-1]  # Reverse the string
            
            end_time = time.perf_counter()
            # Convert to milliseconds with higher precision
            execution_time_ms = (end_time - start_time) * 1000
            # Ensure minimum precision (at least 0.01ms for very fast operations)
            if execution_time_ms < 0.01:
                execution_time_ms = 0.01
            
            time_completed = int(time.time() * 1000)
            
            logger.info(f"[{self.worker_id}] Completed in {execution_time_ms:.2f}ms")
            
            return parallel_services_pb2.StringReverseResponse(
                result=result,
                count=request.repetitions,
                time_sent=request.time_sent,
                time_received=time_received,
                time_completed=time_completed,
                execution_time_ms=execution_time_ms,
                success=True,
                error_message=""
            )
            
        except Exception as e:
            logger.error(f"[{self.worker_id}] Error: {e}")
            return parallel_services_pb2.StringReverseResponse(
                result="",
                count=0,
                time_sent=request.time_sent,
                time_received=time_received,
                time_completed=int(time.time() * 1000),
                execution_time_ms=0,
                success=False,
                error_message=str(e)
            )


def serve(port: int, worker_id: str):
    """Start the String Reverse service server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    parallel_services_pb2_grpc.add_StringReverseServiceServicer_to_server(
        StringReverseService(worker_id), server
    )
    
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    
    logger.info(f"[{worker_id}] String Reverse Service started on port {port}")
    logger.info("Waiting for requests...")
    
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logger.info(f"[{worker_id}] Shutting down...")
        server.stop(0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='String Reverse Service Worker')
    parser.add_argument('--port', type=int, required=True, help='Port to listen on')
    parser.add_argument('--id', type=str, required=True, help='Worker ID')
    
    args = parser.parse_args()
    
    serve(args.port, args.id)

