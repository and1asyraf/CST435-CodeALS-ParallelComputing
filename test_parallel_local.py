"""
Test script to start all 3 services locally and test them
"""
import subprocess
import time
import sys
import os

def main():
    print("="*70)
    print("TESTING PARALLEL SERVICES LOCALLY")
    print("="*70)
    
    workers = []
    
    try:
        # Start services
        print("\nStarting services...")
        
        services = [
            ("worker_helloworld.py", 50051, "helloworld-1"),
            ("worker_prime.py", 50052, "prime-1"),
            ("worker_reverse.py", 50053, "reverse-1")
        ]
        
        for script, port, worker_id in services:
            print(f"  Starting {worker_id} on port {port}...")
            proc = subprocess.Popen(
                [sys.executable, script, "--port", str(port), "--id", worker_id],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
            )
            workers.append(proc)
            time.sleep(0.5)
        
        print(f"\nStarted {len(workers)} services successfully!")
        print("Waiting for services to initialize (3 seconds)...")
        time.sleep(3)
        
        # Run the client
        print("\n" + "="*70)
        print("Running Parallel Client...")
        print("="*70 + "\n")
        
        result = subprocess.run(
            [sys.executable, "parallel_client.py"],
            capture_output=False
        )
        
        if result.returncode == 0:
            print("\n" + "="*70)
            print("SUCCESS! All services tested successfully!")
            print("="*70)
        else:
            print("\n" + "="*70)
            print("ERROR! Test failed.")
            print("="*70)
        
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
    except Exception as e:
        print(f"\n\nError during test: {e}")
    finally:
        # Cleanup: terminate all workers
        print("\n\nCleaning up services...")
        for i, proc in enumerate(workers, 1):
            try:
                proc.terminate()
                proc.wait(timeout=2)
                print(f"  Service {i} stopped.")
            except:
                proc.kill()
                print(f"  Service {i} force stopped.")
        
        print("\nAll services stopped. Test complete!")


if __name__ == "__main__":
    main()

