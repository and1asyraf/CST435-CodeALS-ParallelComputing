"""
Parallel Services Client
Calls 3 different services and measures performance with timing metrics
"""
import grpc
import time
import argparse
import parallel_services_pb2
import parallel_services_pb2_grpc

def call_hello_world_service(address: str, repetitions: int):
    """Call Hello World Service and measure timing"""
    print("\n" + "="*70)
    print("SERVICE 1: HELLO WORLD")
    print("="*70)
    
    try:
        # Connect to service
        channel = grpc.insecure_channel(address)
        stub = parallel_services_pb2_grpc.HelloWorldServiceStub(channel)
        
        # Record time_sent RIGHT BEFORE making the call
        time_sent = int(time.time() * 1000)  # milliseconds
        
        # Create request
        request = parallel_services_pb2.HelloWorldRequest(
            repetitions=repetitions,
            time_sent=time_sent
        )
        
        print(f"Sending request: Say Hello World {repetitions} times")
        print(f"Time Sent (Client): {time_sent} ms")
        
        # Make the call
        response = stub.SayHelloWorld(request)
        
        # Record time_received RIGHT AFTER receiving response
        time_received_client = int(time.time() * 1000)
        
        # Validate timing sequence (server should receive after client sends)
        if response.time_received < time_sent:
            # Clock sync issue - adjust server time_received to be at least time_sent
            server_time_received = max(response.time_received, time_sent)
            print(f"⚠️  Warning: Clock sync detected. Adjusted server time_received.")
        else:
            server_time_received = response.time_received
        
        # Calculate metrics
        round_trip_time = time_received_client - time_sent
        network_overhead = round_trip_time - response.execution_time_ms
        
        # Ensure execution_time is at least 0.01ms for display
        execution_time_display = max(response.execution_time_ms, 0.01)
        
        # Calculate relative times
        network_delay_to_server = server_time_received - time_sent
        server_processing_time = response.time_completed - server_time_received
        round_trip_from_sent = time_received_client - time_sent
        
        # Display results
        print(f"\nResponse received!")
        print(f"Result: {response.result}")
        print(f"Count: {response.count}")
        print("\n" + "-"*70)
        print("TIMING METRICS:")
        print("-"*70)
        print(f"Time Sent (Client):              {time_sent} ms")
        print(f"Time Received (Server):          {server_time_received} ms  (+{network_delay_to_server:.2f} ms from sent)")
        print(f"Time Completed (Server):         {response.time_completed} ms  (+{server_processing_time:.2f} ms from received)")
        print(f"Time Received (Client):          {time_received_client} ms  (+{round_trip_from_sent:.2f} ms from sent)")
        print(f"\nServer Execution Time:           {execution_time_display:.2f} ms")
        print(f"Round Trip Time:                 {round_trip_time:.2f} ms")
        print(f"Network Overhead (estimated):    {network_overhead:.2f} ms")
        print(f"Success: {response.success}")
        
        channel.close()
        
        return {
            'service': 'Hello World',
            'time_sent': time_sent,
            'time_received': time_received_client,
            'execution_time': execution_time_display,  # For display
            'execution_time_actual': response.execution_time_ms,  # For accurate comparison
            'round_trip_time': round_trip_time,
            'network_overhead': network_overhead,
            'success': response.success
        }
        
    except Exception as e:
        print(f"Error calling Hello World service: {e}")
        return None


def call_prime_number_service(address: str, start: int, end: int):
    """Call Prime Number Service and measure timing"""
    print("\n" + "="*70)
    print("SERVICE 2: PRIME NUMBER FINDER")
    print("="*70)
    
    try:
        # Connect to service
        channel = grpc.insecure_channel(address)
        stub = parallel_services_pb2_grpc.PrimeNumberServiceStub(channel)
        
        # Record time_sent RIGHT BEFORE making the call
        time_sent = int(time.time() * 1000)
        
        # Create request
        request = parallel_services_pb2.PrimeNumberRequest(
            start=start,
            end=end,
            time_sent=time_sent
        )
        
        print(f"Sending request: Find primes from {start} to {end}")
        print(f"Time Sent (Client): {time_sent} ms")
        
        # Make the call
        response = stub.FindPrimes(request)
        
        # Record time_received RIGHT AFTER receiving response
        time_received_client = int(time.time() * 1000)
        
        # Validate timing sequence (server should receive after client sends)
        if response.time_received < time_sent:
            server_time_received = max(response.time_received, time_sent)
            print(f"⚠️  Warning: Clock sync detected. Adjusted server time_received.")
        else:
            server_time_received = response.time_received
        
        # Calculate metrics
        round_trip_time = time_received_client - time_sent
        network_overhead = round_trip_time - response.execution_time_ms
        
        # Ensure execution_time is at least 0.01ms for display
        execution_time_display = max(response.execution_time_ms, 0.01)
        
        # Calculate relative times
        network_delay_to_server = server_time_received - time_sent
        server_processing_time = response.time_completed - server_time_received
        round_trip_from_sent = time_received_client - time_sent
        
        # Display results
        print(f"\nResponse received!")
        print(f"Found {response.count} prime numbers")
        if response.count <= 20:
            print(f"Primes: {list(response.primes)}")
        else:
            print(f"First 10 primes: {list(response.primes[:10])}")
            print(f"Last 10 primes: {list(response.primes[-10:])}")
        
        print("\n" + "-"*70)
        print("TIMING METRICS:")
        print("-"*70)
        print(f"Time Sent (Client):              {time_sent} ms")
        print(f"Time Received (Server):          {server_time_received} ms  (+{network_delay_to_server:.2f} ms from sent)")
        print(f"Time Completed (Server):         {response.time_completed} ms  (+{server_processing_time:.2f} ms from received)")
        print(f"Time Received (Client):          {time_received_client} ms  (+{round_trip_from_sent:.2f} ms from sent)")
        print(f"\nServer Execution Time:           {execution_time_display:.2f} ms")
        print(f"Round Trip Time:                 {round_trip_time:.2f} ms")
        print(f"Network Overhead (estimated):    {network_overhead:.2f} ms")
        print(f"Success: {response.success}")
        
        channel.close()
        
        return {
            'service': 'Prime Finder',
            'time_sent': time_sent,
            'time_received': time_received_client,
            'execution_time': execution_time_display,  # For display
            'execution_time_actual': response.execution_time_ms,  # For accurate comparison
            'round_trip_time': round_trip_time,
            'network_overhead': network_overhead,
            'success': response.success,
            'result_count': response.count
        }
        
    except Exception as e:
        print(f"Error calling Prime Number service: {e}")
        return None


def call_string_reverse_service(address: str, text: str, repetitions: int):
    """Call String Reverse Service and measure timing"""
    print("\n" + "="*70)
    print("SERVICE 3: STRING REVERSER")
    print("="*70)
    
    try:
        # Connect to service
        channel = grpc.insecure_channel(address)
        stub = parallel_services_pb2_grpc.StringReverseServiceStub(channel)
        
        # Record time_sent RIGHT BEFORE making the call
        time_sent = int(time.time() * 1000)
        
        # Create request
        request = parallel_services_pb2.StringReverseRequest(
            text=text,
            repetitions=repetitions,
            time_sent=time_sent
        )
        
        print(f"Sending request: Reverse '{text}' {repetitions} times")
        print(f"Time Sent (Client): {time_sent} ms")
        
        # Make the call
        response = stub.ReverseString(request)
        
        # Record time_received RIGHT AFTER receiving response
        time_received_client = int(time.time() * 1000)
        
        # Validate timing sequence (server should receive after client sends)
        if response.time_received < time_sent:
            server_time_received = max(response.time_received, time_sent)
            print(f"⚠️  Warning: Clock sync detected. Adjusted server time_received.")
        else:
            server_time_received = response.time_received
        
        # Calculate metrics
        round_trip_time = time_received_client - time_sent
        network_overhead = round_trip_time - response.execution_time_ms
        
        # Ensure execution_time is at least 0.01ms for display
        execution_time_display = max(response.execution_time_ms, 0.01)
        
        # Calculate relative times
        network_delay_to_server = server_time_received - time_sent
        server_processing_time = response.time_completed - server_time_received
        round_trip_from_sent = time_received_client - time_sent
        
        # Display results
        print(f"\nResponse received!")
        print(f"Original: {text}")
        print(f"Result: {response.result}")
        print(f"Reversals performed: {response.count}")
        
        print("\n" + "-"*70)
        print("TIMING METRICS:")
        print("-"*70)
        print(f"Time Sent (Client):              {time_sent} ms")
        print(f"Time Received (Server):          {server_time_received} ms  (+{network_delay_to_server:.2f} ms from sent)")
        print(f"Time Completed (Server):         {response.time_completed} ms  (+{server_processing_time:.2f} ms from received)")
        print(f"Time Received (Client):          {time_received_client} ms  (+{round_trip_from_sent:.2f} ms from sent)")
        print(f"\nServer Execution Time:           {execution_time_display:.2f} ms")
        print(f"Round Trip Time:                 {round_trip_time:.2f} ms")
        print(f"Network Overhead (estimated):    {network_overhead:.2f} ms")
        print(f"Success: {response.success}")
        
        channel.close()
        
        return {
            'service': 'String Reverser',
            'time_sent': time_sent,
            'time_received': time_received_client,
            'execution_time': execution_time_display,  # For display
            'execution_time_actual': response.execution_time_ms,  # For accurate comparison
            'round_trip_time': round_trip_time,
            'network_overhead': network_overhead,
            'success': response.success
        }
        
    except Exception as e:
        print(f"Error calling String Reverse service: {e}")
        return None


def display_comparison(results):
    """Display comparison of all 3 services"""
    print("\n" + "="*70)
    print("PERFORMANCE COMPARISON - ALL 3 SERVICES")
    print("="*70)
    
    print(f"\n{'Service':<20} {'Execution (ms)':<15} {'Round Trip (ms)':<18} {'Network OH (ms)':<15}")
    print("-"*70)
    
    for result in results:
        if result:
            print(f"{result['service']:<20} {result['execution_time']:<15.2f} "
                  f"{result['round_trip_time']:<18.2f} {result['network_overhead']:<15.2f}")
    
    print("\n" + "="*70)
    print("ANALYSIS:")
    print("="*70)
    
    valid_results = [r for r in results if r]
    if valid_results:
        # Use actual execution time for accurate comparison (not the display value with minimum threshold)
        fastest = min(valid_results, key=lambda x: x.get('execution_time_actual', x['execution_time']))
        slowest = max(valid_results, key=lambda x: x.get('execution_time_actual', x['execution_time']))
        
        print(f"Fastest Service: {fastest['service']} ({fastest['execution_time']:.2f} ms)")
        print(f"Slowest Service: {slowest['service']} ({slowest['execution_time']:.2f} ms)")
        
        avg_execution = sum(r['execution_time'] for r in valid_results) / len(valid_results)
        avg_round_trip = sum(r['round_trip_time'] for r in valid_results) / len(valid_results)
        avg_network = sum(r['network_overhead'] for r in valid_results) / len(valid_results)
        
        print(f"\nAverage Execution Time: {avg_execution:.2f} ms")
        print(f"Average Round Trip Time: {avg_round_trip:.2f} ms")
        print(f"Average Network Overhead: {avg_network:.2f} ms")


def main():
    parser = argparse.ArgumentParser(description='Parallel Services Client')
    parser.add_argument('--hello-addr', type=str, default='localhost:50051',
                       help='Hello World service address')
    parser.add_argument('--prime-addr', type=str, default='localhost:50052',
                       help='Prime Number service address')
    parser.add_argument('--reverse-addr', type=str, default='localhost:50053',
                       help='String Reverse service address')
    parser.add_argument('--hello-reps', type=int, default=10,
                       help='Hello World repetitions')
    parser.add_argument('--prime-start', type=int, default=1,
                       help='Prime number range start')
    parser.add_argument('--prime-end', type=int, default=10000,
                       help='Prime number range end')
    parser.add_argument('--reverse-text', type=str, default='Parallel Computing with Docker and gRPC',
                       help='Text to reverse')
    parser.add_argument('--reverse-reps', type=int, default=1,
                       help='String reverse repetitions')
    
    args = parser.parse_args()
    
    print("="*70)
    print("PARALLEL COMPUTING - 3 DIFFERENT SERVICES")
    print("="*70)
    print("\nCalling 3 different services in parallel computing setup:")
    print(f"1. Hello World Service  ({args.hello_addr})")
    print(f"2. Prime Number Service ({args.prime_addr})")
    print(f"3. String Reverse Service ({args.reverse_addr})")
    
    # Call all 3 services
    results = []
    
    result1 = call_hello_world_service(args.hello_addr, args.hello_reps)
    results.append(result1)
    
    time.sleep(0.5)  # Small delay between services
    
    result2 = call_prime_number_service(args.prime_addr, args.prime_start, args.prime_end)
    results.append(result2)
    
    time.sleep(0.5)
    
    result3 = call_string_reverse_service(args.reverse_addr, args.reverse_text, args.reverse_reps)
    results.append(result3)
    
    # Display comparison
    display_comparison(results)
    
    print("\n" + "="*70)
    print("ALL SERVICES COMPLETED!")
    print("="*70)


if __name__ == '__main__':
    main()

