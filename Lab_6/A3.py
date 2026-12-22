import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from A1 import load_users_data, load_workouts_data
from A2 import add_workouts_to_users

def plot_workout_types(workouts):
    types = {}
    for workout in workouts:
        types[workout['type']] = types.get(workout['type'], 0) + 1
    plt.figure(figsize=(8, 8))
    plt.pie(list(types.values()), labels=list(types.keys()), autopct='%1.1f%%', startangle=90)
    plt.title('Распределение типов тренировок')
    plt.show()

def plot_user_activity(users):
    sorted_users = sorted(users, key=lambda u: len(u['workouts']), reverse=True)
    names = [user['name'] for user in sorted_users]
    counts = [len(user['workouts']) for user in sorted_users]
    plt.figure(figsize=(12, 6))
    bars = plt.bar(names, counts, color='skyblue')
    plt.bar_label(bars)
    plt.title('Активность пользователей (количество тренировок)')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_efficiency(workouts):
    types = {}
    for workout in workouts:
        workout_type = workout['type']
        if workout_type not in types:
            types[workout_type] = []
        types[workout_type].append(workout['calories'] / workout['duration'])

    efficiency = {name: sum(values) / len(values) for name, values in types.items()}
    data = sorted(efficiency.items(), key=lambda x: x[1], reverse=True)
    names = [item[0] for item in data]
    values = [item[1] for item in data]

    plt.figure(figsize=(12, 6))
    bars = plt.bar(names, values, color='purple', alpha=0.7)
    plt.bar_label(bars, fmt='%.2f')
    plt.title('Эффективность тренировок (калории/минуту)')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_user_comparison(users):
    colors = {'продвинутый': 'red', 'средний': 'orange', 'начальный': 'green'}
    data = []
    for user in users:
        calories = sum(workout['calories'] for workout in user['workouts'])
        data.append((user['name'], calories, colors[user['fitness_level']]))
    data.sort(key=lambda x: x[1], reverse=True)

    plt.figure(figsize=(12, 6))
    bars = plt.bar([d[0] for d in data], [d[1] for d in data],
                   color=[d[2] for d in data], alpha=0.7)
    plt.bar_label(bars)
    plt.legend(handles=[Patch(color=color, label=level.capitalize())
                        for level, color in colors.items()])
    plt.title('Сравнение пользователей по общим затраченным калориям')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    users = load_users_data()
    workouts = load_workouts_data()
    add_workouts_to_users(users, workouts)
    plot_workout_types(workouts)
    plot_user_activity(users)
    plot_efficiency(workouts)
    plot_user_comparison(users)