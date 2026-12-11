# 1. commit
# удаление ключа прописывается через None -> 'a':None -> удалит ключ 'a'
# версии нумеруются последовательно целыми числами (1, 2, 3, ...)
# новая версия не создается, если фактически никаких изменений не было
# 2. get
# возвращать глубокую копию
# если version_id не существует, возвращать None
# 3. diff
# если версии не существует, возвращается None
# 4. rollback
# версии не исчезают, а сохраняются в библиотеке (bibli)
# при использование rollback заменяется текущее значение store на какое-то из значений других версий, но само количество версий остается неизменным

import copy

store = {}
bibli = {}

def commit(store:dict, patch) -> int:
    newStore = store|patch
    if None in newStore.values():
        for k, v in (list(newStore.items())):
            if v == None:
                newStore.pop(k)
    if store == (newStore):
        return None
    if bibli == {}:
        k = 1
        bibli[1] = copy.deepcopy(newStore)
    else:
        k = (max(bibli.keys()))+1
        bibli[k] = copy.deepcopy(newStore)
    store.clear()
    store.update(newStore)
    return k

def get(store:dict, version_id:int)->dict:
    return copy.deepcopy(bibli.get(version_id, None))

def diff(v1:int, v2:int) -> dict:
    if v1 in bibli and v2 in bibli:
        return {
            'added': {k:bibli[v2][k] for k in (bibli[v2].keys()-bibli[v1].keys())},
            'removed': {k:bibli[v1][k] for k in (bibli[v1].keys()-bibli[v2].keys())},
            'changed': {k:(bibli[v1][k], bibli[v2][k]) for k in (bibli[v1].keys() & bibli[v2].keys()) if bibli[v1][k] != bibli[v2][k]}
            }
    else: return None

def rollback(store:dict, v_id:int):
    if v_id in bibli:
        store.clear()
        store.update(copy.deepcopy(bibli.get(v_id)))
    else: return 'Такой версии не существует'

v1 = commit(store, {"a": 1, "b": 2})
v2 = commit(store, {"b": 3, "c": 4})
v3 = commit(store, {"a": 10})
v4 = commit(store, {"a": None})

print(get(store, v1))   # {'a': 1, 'b': 2}
print(get(store, v2))   # {'a': 1, 'b': 3, 'c': 4}
print(get(store, v3))   # {'a': 10, 'b': 3, 'c': 4}
print(get(store, v4))

print(diff(v1, v2))     # {'added': {'c': 4}, 'removed': {}, 'changed': {'b': (2, 3)}}
print(diff(v2, v3))     # {'added': {}, 'removed': {}, 'changed': {'a': (1, 10)}}

rollback(store, v1)
print(store)            # {'a': 1, 'b': 2}
