import re

def parse_driver_version(nvidia_smi_output):
    match = re.search(r"Driver Version:\s+([\d.]+)", nvidia_smi_output)
    return match.group(1) if match else None

def parse_cuda_version(nvidia_smi_output):
    match = re.search(r"CUDA Version:\s+([\d.]+)", nvidia_smi_output)
    return match.group(1) if match else None

def parse_gpu_list(nvidia_smi_l_output):
    gpus = []
    for line in nvidia_smi_l_output.splitlines():
        if "GPU" in line:
            gpus.append(line.strip())
    return gpus
