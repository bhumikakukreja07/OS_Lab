import threading
import time

numOfThreads = 4
incPerThread = 1000
unsafeCtr = 0

def unsafeWorker():
    global unsafeWorker

    for _ in range(incPerThread):
        oldVal = unsafeCtr
        time.sleep(0)
        unsafeCtr = oldVal + 1

def runUnsafe():
    global runUnsafe
    unsafeCtr = 0
    threads = []
    startTime = time.perf_counter()

    for _ in range(numOfThreads):
        t = threading.Thread(target= unsafeWorker)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    elapsed = time.perf_counter() - startTime
    return unsafeCtr, elapsed
mutexCtr = 0
mutex = threading.Lock()

def mutexWorker():
    global mutexWorker

    for _ in range(incPerThread):
        with mutex:
            oldVal = mutexCtr
            time.sleep(0)
            mutexCtr = oldVal + 1

def runMutex():
    global mutexCtr
    mutexCtr = 0
    threads = []
    startTime = time.perf_counter()

    for _ in range(numOfThreads):
        t = threading.Thread(target= mutexWorker)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - startTime
    return mutexCtr, elapsed

semaphoreCtr = 0
binarySemaphore = threading.Semaphore(1)

def semaphoreWorker():
    global semaphoreCtr
    for _ in range(incPerThread):
        with binarySemaphore:
            oldVal = semaphoreCtr
            time.sleep(0)
            semaphoreCtr = oldVal + 1
def runSemaphore():
    global semaphoreCtr
    semaphoreCtr = 0
    threads = []
    startTime = time.perf_counter()

    for _ in range(numOfThreads):
        t = threading.Thread(target= semaphoreWorker)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - startTime
    return semaphoreCtr, elapsed
def main():
    expected = numOfThreads * incPerThread
    print("SHARED COUNTER EXPERIMENT")
    print("THREADS: ", numOfThreads)
    print("INCREMENTS PER THREAD: ", incPerThread)
    print("EXPECTED FINAL VALUE: ", expected)
    unsafeVal, unsafeTime = runUnsafe()
    mutexVal, mutexTime = runMutex()
    semaphoreVal, semaphoreTime = runSemaphore()
    print("\nRESULTS:")
    print("\nWITHOUT SYNCRONIZATION")
    print("ACTUAL VALUE: ", unsafeVal)
    print("CORRECT: ", unsafeVal == expected)
    print("TIME: {unsafeTime:4f} seconds")
    print("\nWITH MUTEX")
    print("ACTUAL VALUE: ", mutexVal)
    print("CORRECT? : ", mutexVal == expected)
    print(f"Time : {mutexTime:4f} seconds")
    print("\nWITH BINARY SEMAPHORE")
    print("ACTUAL VALUE: ", semaphoreVal)
    print("CORRECT: ", semaphoreVal == expected)
    print(f"TIME : {semaphoreTime:4f} seconds")
if __name__ == "__main__":
    main()