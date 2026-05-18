# Инволютивный алгоритм построения базисов Грёбнера

[![CI](https://github.com/SpelovA/involutive-grobner-basis/actions/workflows/ci.yml/badge.svg)](https://github.com/SpelovA/involutive-grobner-basis/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Программная реализация инволютивного алгоритма построения базисов Грёбнера для полиномиальных систем.  
Проект выполняется в рамках учебной практики.  
**Текущая стадия:** рабочий Python-прототип, C++ ядро в разработке.

## Возможности

- Вычисление инволютивных базисов Грёбнера (демо-режим на Python)
- Поддержка делений Жане и Тома
- Мономиальные порядки: lex, degrevlex
- Поля: рациональные числа (Q) и конечные поля (Z_p)
- Ввод/вывод в формате XML
- Автоматическая генерация метрик производительности
- Графический интерфейс (PyQt5)
- CI/CD через GitHub Actions

## Быстрый старт (Windows / Linux / macOS)

### 1. Клонирование репозитория
```bash
git clone https://github.com/SpelovA/involutive-grobner-basis.git
cd involutive-grobner-basis