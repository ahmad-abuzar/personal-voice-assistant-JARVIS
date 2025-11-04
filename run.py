 

# import multiprocessing
# import subprocess

# # To run Jarvis
# def startJarvis():
#         # Code for process 1
#         print("Process 1 is running.")
#         from main import start
#         start()

# # To run hotword
# def listenHotword():
#         # Code for process 2
#         print("Process 2 is running.")
#         from engine.features import hotword
#         hotword()


#     # Start both processes
# if __name__ == '__main__':
#         p1 = multiprocessing.Process(target=startJarvis)
#         p2 = multiprocessing.Process(target=listenHotword)
#         p1.start()
#         p2.start()
#         p1.join()

#         if p2.is_alive():
#             p2.terminate()
#             p2.join()

#         print("system stop")






import multiprocessing
import subprocess
import os

def startJarvis():
    print("Process 1 is running.")
    from main import start
    start()

def listenHotword():
    print("Process 2 is running.")
    from engine.features import hotword
    hotword()

if __name__ == '__main__':
    # ---- Optional, fast, non-blocking Wi-Fi ADB init ----
    try:
        import adb_helper
        # Only runs if JARVIS_DEVICE is set and JARVIS_SKIP_ADB != 1
        adb_helper.init_from_env_async()
    except Exception as e:
        print(f"[ADB] Helper not initialized: {e}")
    # -----------------------------------------------------

    # (Windows default is 'spawn'; keep explicit if you bundle later)
    # multiprocessing.set_start_method('spawn', force=True)

    p1 = multiprocessing.Process(target=startJarvis, name="JarvisUI")
    p2 = multiprocessing.Process(target=listenHotword, name="Hotword")

    p1.start()
    p2.start()

    # Wait for UI process to finish
    p1.join()

    # Ensure hotword process stops too
    if p2.is_alive():
        p2.terminate()
        p2.join()

    print("system stop")
