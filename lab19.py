import os
import time
import sys

def delete_old_files(directory, days):
    """Удаляет файлы старше указанного количества дней."""
    current_time = time.time()
    cutoff_time = current_time - (days * 24 * 60 * 60)
    
    deleted_count = 0
    
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        
        if os.path.isfile(filepath):
            file_mtime = os.path.getmtime(filepath)
            
            if file_mtime < cutoff_time:
                os.remove(filepath)
                print(f"Удалён: {filename}")
                deleted_count += 1
    
    print(f"\nВсего удалено файлов: {deleted_count}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Использование: python lab19.py <директория> <количество_дней>")
        sys.exit(1)
    
    directory = sys.argv[1]
    days = int(sys.argv[2])
    
    if not os.path.isdir(directory):
        print(f"Ошибка: директория '{directory}' не существует")
        sys.exit(1)
    
    print(f"Удаление файлов старше {days} дней в директории: {directory}")
    print("-" * 50)
    
    delete_old_files(directory, days)
