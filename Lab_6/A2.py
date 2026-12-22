from A1 import load_users_data, load_workouts_data

def add_workouts_to_users(users, workouts):
    for user in users:
        user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]

def analyze_user_activity(users):
    sorted_users = sorted(users, key=lambda u: len(u['workouts']), reverse=True)
    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    number = 1
    for user in sorted_users[:3]:
        calories = sum(workout['calories'] for workout in user['workouts'])
        duration = sum(workout['duration'] for workout in user['workouts'])
        print(f" {number}. {user['name']} ({user['fitness_level']}):")
        print(f"Тренировок: {len(user['workouts'])}")
        print(f"Калорий: {calories}")
        print(f"Время: {duration / 60:.1f} часов")
        number += 1

def analyze_workout_types(workouts):
    types = {}
    for workout in workouts:
        workout_type = workout['type']
        if workout_type not in types:
            types[workout_type] = []
        types[workout_type].append(workout)

    print("\nРАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for workout_type, items in types.items():
        count = len(items)
        percent = count / len(workouts) * 100
        duration = sum(workout['duration'] for workout in items) / count
        calories = sum(workout['calories'] for workout in items) / count
        print(f" {workout_type.capitalize()}: {count} тренировок ({percent:.1f}%)")
        print(f"Средняя длительность: {duration:.0f} мин")
        print(f"Средние калории: {calories:.0f} ккал")

def find_user_workouts(users, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user is None:
        return []
    return user['workouts']

def analyze_user(user, workouts):
    calories = sum(workout['calories'] for workout in workouts)
    duration = sum(workout['duration'] for workout in workouts)
    distance = sum(workout['distance'] for workout in workouts)
    types = [workout['type'] for workout in workouts]

    print(f"\nДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {len(workouts)}")
    print(f"Сожжено калорий: {calories}")
    print(f"Общее время: {duration / 60:.1f} часов")
    print(f"Пройдено дистанции: {distance:.1f} км")
    if workouts:
        print(f"Средние калории за тренировку: {calories / len(workouts):.0f}")
        print(f"Любимый тип тренировки: {max(types, key=types.count)}")

if __name__ == '__main__':
    users = load_users_data()
    workouts = load_workouts_data()
    add_workouts_to_users(users, workouts)
    analyze_user_activity(users)
    analyze_workout_types(workouts)
    user_name = 'Борис'
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user is None:
        print("Пользователь не найден")
    else:
        analyze_user(user, find_user_workouts(users, user_name))