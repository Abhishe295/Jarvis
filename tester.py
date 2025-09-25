import time
import psutil
import platform
import os
import multiprocessing
import numpy as np

# Try GPU libs
gpu_available = False
try:
    import torch
    if torch.cuda.is_available():
        gpu_available = True
except ImportError:
    pass

def cpu_test():
    print("🔹 Running CPU Test...")
    start = time.time()
    size = 2000
    A = np.random.rand(size, size)
    B = np.random.rand(size, size)
    C = A @ B
    end = time.time()
    print(f"CPU Test (Matrix Multiplication {size}x{size}) took: {end - start:.2f} seconds")

def ram_test():
    print("\n🔹 Running RAM Test...")
    start = time.time()
    x = [0] * (10**7)  # allocate ~80 MB
    end = time.time()
    print(f"RAM Test (Allocate List of 10 million ints) took: {end - start:.2f} seconds")
    del x

def disk_test():
    print("\n🔹 Running Disk Test...")
    test_file = "disk_speed_test.tmp"
    data = os.urandom(100 * 1024 * 1024)  # 100 MB
    start = time.time()
    with open(test_file, "wb") as f:
        f.write(data)
    write_time = time.time() - start

    start = time.time()
    with open(test_file, "rb") as f:
        _ = f.read()
    read_time = time.time() - start
    os.remove(test_file)

    print(f"Disk Write (100MB): {write_time:.2f} seconds")
    print(f"Disk Read  (100MB): {read_time:.2f} seconds")

def gpu_test():
    if not gpu_available:
        print("\n🔹 GPU Test Skipped (PyTorch with CUDA not available)")
        return
    print("\n🔹 Running GPU Test (RTX 3050)...")
    device = torch.device("cuda")
    size = 5000
    A = torch.rand(size, size, device=device)
    B = torch.rand(size, size, device=device)
    torch.cuda.synchronize()
    start = time.time()
    C = A @ B
    torch.cuda.synchronize()
    end = time.time()
    print(f"GPU Test (Matrix Multiplication {size}x{size}) took: {end - start:.4f} seconds")

def system_info():
    print("\n🔹 System Info")
    print("OS:", platform.system(), platform.release())
    print("CPU:", platform.processor())
    print("Cores:", multiprocessing.cpu_count())
    ram = psutil.virtual_memory()
    print("RAM:", round(ram.total / (1024**3), 2), "GB")
    print("Disk:", round(psutil.disk_usage('/').total / (1024**3), 2), "GB total")
    if gpu_available:
        print("GPU:", torch.cuda.get_device_name(0))

if __name__ == "__main__":
    system_info()
    cpu_test()
    ram_test()
    disk_test()
    gpu_test()
    print("\n✅ Done! Now you can see how your CPU, RAM, Disk, and GPU all compare.")
