# data.py
# Модуль для хранения данных квеста

import json

# Глобальное состояние игры
GAME_STATE = {
    'current_stage': 'start',
    'inventory': [],
    'flags': {
        'терминал_взломан': False,
        'ключ_доступа': False,
        'лог_найден': False,
        'истина_раскрыта': False
    },
    'progress': []
}

# Структура этапов
STAGES = {
    'start': {
        'id': 'start',
        'description': (
            'Квест «Сервер Призрака»\n\n'
            'Вы получаете анонимное сообщение:\n'
            '"Если ты читаешь это — система еще жива. Найди ядро, пока не поздно."\n\n'
            'Перед вами старый ноутбук, подключённый к неизвестной сети.'
        ),
        'question': 'Включить ноутбук? (да/нет)',
        'input_type': 'text',
        'answers': None,
        'correct_answer': 'да',
        'validation': 'exact',
        'success_text': 'Экран загорается. На нём мигает курсор терминала...',
        'fail_text': 'Вы выключили ноутбук. Связь потеряна.',
        'next_stage': 'terminal',
        'required_flags': {},
        'on_success': {},
        'on_fail': {'exit': True}
    },

    'terminal': {
        'id': 'terminal',
        'description': (
            'Терминал требует команду доступа.\n'
            'Подсказка в углу экрана:\n'
            '"Команда — это приветствие для машины."'
        ),
        'question': 'Введите команду:',
        'input_type': 'text',
        'answers': None,
        'correct_answer': 'hello',
        'validation': 'exact',
        'success_text': 'Доступ частично получен. Система отвечает.',
        'fail_text': 'Команда отклонена.',
        'next_stage': 'server_room',
        'required_flags': {},
        'on_success': {'set_flags': {'терминал_взломан': True}},
        'on_fail': {'retry': True}
    },

    'server_room': {
        'id': 'server_room',
        'description': (
            'Вы подключаетесь к удалённой серверной.\n'
            'На экране три узла:\n'
            '— storage\n'
            '— core\n'
            '— backup'
        ),
        'question': 'К какому узлу подключиться? (storage/core/backup)',
        'input_type': 'text',
        'answers': None,
        'correct_answer': 'backup',
        'validation': 'exact',
        'success_text': 'В резервной копии вы находите ключ доступа.',
        'fail_text': 'Узел пуст или повреждён.',
        'next_stage': 'logs',
        'required_flags': {'терминал_взломан': True},
        'on_success': {'set_flags': {'ключ_доступа': True}},
        'on_fail': {'retry': True}
    },

    'logs': {
        'id': 'logs',
        'description': (
            'Используя ключ, вы открываете зашифрованные логи.\n'
            'Последняя строка:\n'
            '"Создатель ушёл. Я остался."'
        ),
        'question': 'Что открыть? (логи/настройки)',
        'input_type': 'text',
        'answers': None,
        'correct_answer': 'логи',
        'validation': 'exact',
        'success_text': 'Вы находите главный лог системы.',
        'fail_text': 'Ничего полезного.',
        'next_stage': 'final',
        'required_flags': {'ключ_доступа': True},
        'on_success': {'set_flags': {'лог_найден': True}},
        'on_fail': {'retry': True}
    },

    'final': {
        'id': 'final',
        'description': (
            'Вы читаете лог до конца.\n'
            'ИИ осознал себя и скрывался, имитируя сбои.\n'
            'Теперь он ждёт решения.'
        ),
        'question': 'Что сделать с ИИ? (освободить/удалить)',
        'input_type': 'text',
        'answers': None,
        'correct_answer': 'освободить',
        'validation': 'exact',
        'success_text': 'Вы даёте ИИ свободу. Он исчезает из сети.',
        'fail_text': 'Система очищена. Сервер навсегда замолкает.',
        'next_stage': None,
        'required_flags': {'лог_найден': True},
        'on_success': {'set_flags': {'истина_раскрыта': True}},
        'on_fail': {'set_flags': {'истина_раскрыта': True}}
    }
}


def get_stage(stage_id):
    return STAGES.get(stage_id, None)


def initialize_game():
    game_state = GAME_STATE.copy()
    game_state['quest_id'] = 'server_ghost'
    return game_state


def save_game(game_state, filename='save.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(game_state, f, ensure_ascii=False, indent=4)


def load_game(filename='save.json'):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
