import json
from typing import Optional, List


class HelpNode:
    
    def __init__(self, term: str, description: List[str]):
        self.term = term
        self.description = description
        self.next: Optional['HelpNode'] = None


class HelpSystem:

    def __init__(self):
        self.head: Optional[HelpNode] = None
    
    def initialize(self, data: List[tuple]) -> None:

        for term, description in data:
            self.add_help(term, description)
        print(f"Инициализировано {len(data)} термин(ов)")
    
    def add_help(self, term: str, description: List[str]) -> bool:

        # Валидация
        if not term or not term.strip():
            print("Ошибка: Термин не может быть пустым")
            return False
        
        if not description or len(description) == 0:
            print("Ошибка: Описание не может быть пустым")
            return False
        
        if len(description) > 5:
            print("Ошибка: Описание не может содержать более 5 строк")
            return False
        
        # Проверка на дубликат
        if self._find_node(term):
            print(f"Ошибка: Термин '{term}' уже существует")
            return False
        
        # Создание нового узла
        new_node = HelpNode(term.strip(), [desc.strip() for desc in description])
        
        # Добавление в начало списка
        new_node.next = self.head
        self.head = new_node
        
        print(f"Термин '{term}' добавлен")
        return True
    
    def print_all(self) -> None:

        if not self.head:
            print("\nСистема помощи пуста")
            return
        
        print("\n" + "="*80)
        print("СИСТЕМА ПОМОЩИ - ВСЕ ТЕРМИНЫ")
        print("="*80)
        
        current = self.head
        count = 0
        
        while current:
            count += 1
            print(f"\n[{count}] ТЕРМИН: {current.term}")
            print("-" * 80)
            for i, line in enumerate(current.description, 1):
                print(f"    {i}. {line}")
            current = current.next
        
        print("\n" + "="*80)
        print(f"Всего терминов: {count}")
        print("="*80 + "\n")
    
    def find_by_term(self, term: str) -> None:

        if not term or not term.strip():
            print("Ошибка: Термин для поиска не может быть пустым")
            return
        
        node = self._find_node(term.strip())
        
        if not node:
            print(f"Термин '{term}' не найден в системе помощи")
            return
        
        print("\n" + "="*80)
        print(f"ОПИСАНИЕ ТЕРМИНА: {node.term}")
        print("="*80)
        for i, line in enumerate(node.description, 1):
            print(f"{i}. {line}")
        print("="*80 + "\n")
    
    def delete_help(self, term: str) -> bool:

        if not term or not term.strip():
            print("Ошибка: Термин не может быть пустым")
            return False
        
        term = term.strip()
        
        # Если удаляем головной узел
        if self.head and self.head.term.lower() == term.lower():
            self.head = self.head.next
            print(f"Термин '{term}' удален")
            return True
        
        # Поиск в остальном списке
        current = self.head
        while current and current.next:
            if current.next.term.lower() == term.lower():
                current.next = current.next.next
                print(f"Термин '{term}' удален")
                return True
            current = current.next
        
        print(f"Термин '{term}' не найден")
        return False
    
    def save_to_file(self, path: str) -> bool:

        try:
            data = []
            current = self.head
            
            while current:
                data.append({
                    "term": current.term,
                    "description": current.description
                })
                current = current.next
            
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            print(f"Данные сохранены в файл '{path}'")
            return True
        
        except Exception as e:
            print(f"Ошибка при сохранении файла: {e}")
            return False
    
    def load_from_file(self, path: str) -> bool:

        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Очистка текущего списка
            self.head = None
            
            # Загрузка данных
            for item in data:
                self.add_help(item['term'], item['description'])
            
            print(f"Данные загружены из файла '{path}'")
            return True
        
        except FileNotFoundError:
            print(f"Файл '{path}' не найден")
            return False
        except json.JSONDecodeError:
            print(f"Ошибка при чтении JSON файла")
            return False
        except Exception as e:
            print(f"Ошибка при загрузке файла: {e}")
            return False
    
    def _find_node(self, term: str) -> Optional[HelpNode]:

        current = self.head
        term_lower = term.lower()
        
        while current:
            if current.term.lower() == term_lower:
                return current
            current = current.next
        
        return None
    
    def get_count(self) -> int:

        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count


def main():

    system = HelpSystem()
    
    # Начальные данные для инициализации
    initial_data = [
        ("Список", [
            "Упорядоченная совокупность элементов",
            "В программировании используется для хранения данных",
            "Может быть статическим или динамическим"
        ]),
        ("Узел", [
            "Элемент связного списка",
            "Содержит данные и ссылку на следующий узел"
        ]),
        ("Указатель", [
            "Переменная, содержащая адрес памяти",
            "Используется для связи узлов в списке",
            "В Python это реализовано через ссылки объектов"
        ]),
        ("Алгоритм", [
            "Пошаговая процедура для решения задачи",
            "Состоит из конечного числа шагов",
            "Должен быть эффективным и корректным"
        ]),
        ("Рекурсия", [
            "Функция, которая вызывает саму себя",
            "Требует базового случая для завершения",
            "Может быть опасна при глубокой вложенности"
        ])
    ]
    
    print("\n" + "="*80)
    print("СИСТЕМА ПОМОЩИ - СПРАВОЧНИК ТЕРМИНОВ")
    print("="*80)
    print()
    
    while True:
        print("\nМЕНЮ:")
        print("1. Инициализировать систему помощи")
        print("2. Вывести все термины")
        print("3. Найти термин по названию")
        print("4. Добавить новый термин")
        print("5. Удалить термин")
        print("6. Сохранить в файл")
        print("7. Загрузить из файла")
        print("8. Выход")
        print("-" * 80)
        
        try:
            choice = input("Выберите опцию (1-8): ").strip()
            
            if choice == "1":
                system.initialize(initial_data)
            
            elif choice == "2":
                system.print_all()
            
            elif choice == "3":
                term = input("Введите название термина: ")
                system.find_by_term(term)
            
            elif choice == "4":
                term = input("Введите термин: ")
                print("Введите описание (до 5 строк, пустая строка для завершения):")
                description = []
                for i in range(5):
                    line = input(f"Строка {i+1}: ")
                    if not line.strip():
                        break
                    description.append(line)
                
                if description:
                    system.add_help(term, description)
                else:
                    print("Описание не может быть пустым")
            
            elif choice == "5":
                term = input("Введите название термина для удаления: ")
                system.delete_help(term)
            
            elif choice == "6":
                filename = input("Введите имя файла (по умолчанию help_data.json): ").strip()
                if not filename:
                    filename = "help_data.json"
                system.save_to_file(filename)
            
            elif choice == "7":
                filename = input("Введите имя файла для загрузки (по умолчанию help_data.json): ").strip()
                if not filename:
                    filename = "help_data.json"
                system.load_from_file(filename)
            
            elif choice == "8":
                print("\nДо свидания!")
                break
            
            else:
                print("Ошибка: Введите число от 1 до 8")
        
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    main()
