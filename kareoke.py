import time
import os


YELLOW = "\033[93m"
RESET = "\033[0m"


lyrics = [
    ("Üzülmedin mi kalbimi çarpıp çıkarken?", 4.2),        
    ("Küçülmedin mi aşkla verdiğin sözden cayarken?", 4.8), 
    ("Nasıl bakıyorsun gözlerime veda ederken?", 4.0),      
    ("Ben çok üzüldüm, sen üzülmedin mi?", 4.2)            
]


def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_karaoke_line(line, duration):
    words = line.split()
    total = len(words)
    extra_time_last = duration / total  

    for i in range(total):
        delay = duration / total
        if i == total - 1:
            delay += extra_time_last  
        display = []
        for j, w in enumerate(words):
            if j <= i:
                display.append(f"{YELLOW}{w}{RESET}")
            else:
                display.append(w)
        clear_console()
        print(" ".join(display))
        time.sleep(delay)

# Ana karaoke fonksiyonu
def karaoke_console(lyrics):
    print("🎤 Terminal Karaoke Başlıyor...")
    for line, duration in lyrics:
        print_karaoke_line(line, duration)
    print(":)))))")

if __name__ == "__main__":
    karaoke_console(lyrics)
