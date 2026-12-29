"""Пакет Home Assistant: фразы Алисы для LED-панели. Пишет tools/ha/packages/matrix_panel.yaml."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'packages', '')
SCREENS = [('аквариум', 'AQUARIUM'), ('осень', 'AUTUMN'), ('авиарадар', 'AVIARADAR'), ('календарь', 'CALENDAR'), ('Канны', 'CANNES'), ('футбол', 'FOOTBALL CLOCK'), ('гольф', 'GOLF CLOCK'),
           ('Лас Вегас', 'LAS VEGAS'), ('лазерные часы', 'LASER CLOCK'), ('майнкрафт', 'MINECRAFT'), ('океанариум', 'OCEANARIUM'), ('океан', 'LIVING OCEAN'), ('радио', 'RADIO'),
           ('радар комнаты', 'ROOM RADAR'), ('снукер', 'SNOOKER CLOCK'), ('змейка', 'SNAKE CLOCK'), ('тетрис', 'TETRIS CLOCK'), ('мировые часы', 'WORLD CLOCK'), ('рейсы', 'FLIGHTS'),
           ('поезда', 'TRAINS'), ('биржа', 'MARKETS'), ('портфель', 'PORTFOLIO'), ('яхты', 'YACHTS'), ('музыка', 'MEDIA'), ('страница агента', 'AGENT'), ('визуализатор', 'VISUALIZER'), ('Марта', 'CHASY MARTA')]
M = 'matrix_monitor_'
press = lambda k: ('button.press', 'button.' + M + k, None)
o = ['# Голосовое управление LED-панелью NickoScope-Matrix через Алису. Составлен tools/ha (репозиторий документов), 2026-12-29.',
     '# «Алиса, панель аквариум». Список складывается с фразами NickoScope32 из configuration.yaml; применить: yandex_station_intents.reload.',
     'yandex_station_intents:', '  intents:']


def phrase(name, *does, say=None, extra=()):
    o.append('    %s:' % name)
    assert len(extra) < 4, name                # четыре фразы на сценарий, больше Яндекс не берёт
    if extra:
        o.append('      extra_phrases:')
        o.extend('        - %s' % x for x in extra)
    if say:
        o.append('      say_phrase: >-\n        ' + say)
    assert len(does) == 1, name
    act, entity, data = does[0]
    o.extend(['      action:', '        action: ' + act])
    if entity:
        o.extend(['        target:', '          entity_id: ' + entity])
    if data:
        o.append('        data:')
        o.extend('          %s: "%s"' % kv for kv in data.items())


# В один шаг: «Алиса, агент, включи аквариум». Яндекс даёт четыре фразы на сценарий.
SAY = {'осень': 'осень', 'биржа': 'биржу', 'змейка': 'змейку', 'музыка': 'музыку', 'страница агента': None, 'Марта': None}


def agent(ru):
    ru = SAY.get(ru, ru)
    return ['Агент включи ' + ru, 'Агент покажи ' + ru, 'Агент ' + ru] if ru else []


SCREENS.append(('новый год', 'NEWYEAR CANNES'))
for ru, page in SCREENS:
    phrase('Панель ' + ru, ('select.select_option', 'select.' + M + 'choose', {'option': page}), extra=agent(ru))
phrase('Панель часы', press('home'), extra=['Агент включи часы', 'Агент верни часы', 'Агент часы'])
phrase('Панель дальше', press('next'), extra=['Панель следующий экран', 'Агент дальше', 'Агент следующий экран'])
phrase('Панель назад', press('prev'), extra=['Панель предыдущий экран', 'Агент назад', 'Агент предыдущий экран'])
phrase('Панель карусель', ('switch.turn_on', 'switch.' + M + 'carousel', None), extra=['Агент включи карусель'])
phrase('Панель стоп карусель', ('switch.turn_off', 'switch.' + M + 'carousel', None), extra=['Агент останови карусель', 'Агент выключи карусель'])
step = lambda k, d: ('number.set_value', 'number.' + M + k, {'value': "{{ [[(states('number.%s%s') | int(40)) + %d, 100] | min, %d] | max }}" % (M, k, d, 1 if k == 'brightness' else 0)})
for ru, k, d in (('ярче', 'brightness', 20), ('темнее', 'brightness', -20), ('громче', 'volume', 15), ('тише', 'volume', -15)):
    phrase('Панель ' + ru, step(k, d), extra=['Агент ' + ru, 'Агент сделай ' + ru])
for ru, n in (('минимум', 5), ('половина', 50), ('максимум', 100)):
    phrase('Панель яркость ' + ru, ('number.set_value', 'number.' + M + 'brightness', {'value': n}))
phrase('Панель тишина', press('quiet'), extra=['Панель выключи звук', 'Агент тишина', 'Агент выключи звук'])
phrase('Проверь панель', press('now'), extra=['Как там панель', 'Панель состояние', 'Агент проверь панель'],
       say="{% if is_state('binary_sensor.matrix_monitor_online', 'off') %}Панель не отвечает.{% elif is_state('binary_sensor.matrix_monitor_problem', 'on') %}"
           "На панели неисправность: {{ states('sensor.matrix_monitor_status') }}.{% else %}С панелью всё в порядке, работает {{ states('sensor.matrix_monitor_uptime') | float(0) | round }} часов без перезапуска.{% endif %}")
# Свободная речь: колонка скажет «Слушаю» и откроет навык «Агент Панели» (tools/ha/panel_oracle).
# «Оракул» не годится: у NickoScope32 есть фраза «Оракулум», Алиса их путает.
phrase('Агент', ('panel_oracle.listen', None, None), extra=['Спроси агента', 'Попроси агента', 'Передай агенту'])
os.makedirs(R, exist_ok=True)
open(R + 'matrix_panel.yaml', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(sum(1 for x in o if x.startswith('    ') and not x.startswith('     ')), 'фраз')
