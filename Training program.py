<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>День рождения</title>
    <style>
        body {
            font-family: monospace;
            background: #1e2b3a;
            color: #fff;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        .output {
            background: #0f1922;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            max-width: 650px;
            width: 100%;
            border: 2px solid #4f7cff;
        }
        pre {
            margin: 0;
            color: #4f7cff;
        }
        .info {
            color: #ccc;
            font-size: 14px;
            margin: 10px 0;
        }
        .tablo-grid {
            display: flex;
            justify-content: space-around;
            gap: 10px;
            margin-top: 15px;
        }
        .tablo-grid div {
            text-align: center;
        }
        .tablo-grid .label {
            color: #aaa;
            font-size: 12px;
        }
        .tablo-grid pre {
            font-size: 14px;
            margin: 5px 0;
        }
    </style>
</head>
<body>
<div class="output" id="result"></div>

<script>
    // ============================================================
    // 1. ВВОД ДАННЫХ
    // ============================================================
    var day = parseInt(prompt('Введите день рождения (1-31):'));
    var month = parseInt(prompt('Введите месяц рождения (1-12):'));
    var year = parseInt(prompt('Введите год рождения (например, 2000):'));

    if (isNaN(day) || isNaN(month) || isNaN(year) || day < 1 || day > 31 || month < 1 || month > 12 || year < 1900) {
        alert('Ошибка! Введите корректные данные.');
        throw new Error('Некорректный ввод');
    }

    var birthDate = new Date(year, month - 1, day);
    var today = new Date();

    // ============================================================
    // 2. ФУНКЦИИ
    // ============================================================
    function getDayOfWeek(date) {
        var days = ['Воскресенье', 'Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота'];
        return days[date.getDay()];
    }

    function isLeapYear(y) {
        return (y % 4 === 0 && y % 100 !== 0) || (y % 400 === 0);
    }

    function getAge(birth, current) {
        var age = current.getFullYear() - birth.getFullYear();
        var m = current.getMonth() - birth.getMonth();
        if (m < 0 || (m === 0 && current.getDate() < birth.getDate())) {
            age--;
        }
        return age;
    }

    // ============================================================
    // 3. РИСОВАНИЕ ЦИФР ЗВЁЗДОЧКАМИ (3x5)
    // ============================================================
    var digits = {
        '0': ['***', '* *', '* *', '* *', '***'],
        '1': [' * ', '** ', ' * ', ' * ', '***'],
        '2': ['***', '  *', '***', '*  ', '***'],
        '3': ['***', '  *', '***', '  *', '***'],
        '4': ['* *', '* *', '***', '  *', '  *'],
        '5': ['***', '*  ', '***', '  *', '***'],
        '6': ['***', '*  ', '***', '* *', '***'],
        '7': ['***', '  *', '  *', '  *', '  *'],
        '8': ['***', '* *', '***', '* *', '***'],
        '9': ['***', '* *', '***', '  *', '***']
    };

    // Рисует число (день или месяц) – всегда 2 цифры с пробелом между ними
    function renderTwoDigits(num) {
        var str = String(num);
        if (str.length === 1) str = '0' + str;
        var lines = [];
        for (var row = 0; row < 5; row++) {
            var line = '';
            for (var i = 0; i < str.length; i++) {
                line += digits[str[i]][row];
                if (i < str.length - 1) line += ' ';
            }
            lines.push(line);
        }
        return lines;
    }

    // Рисует год (4 цифры) – каждая цифра через пробел
    function renderYear(num) {
        var str = String(num);
        var lines = [];
        for (var row = 0; row < 5; row++) {
            var line = '';
            for (var i = 0; i < str.length; i++) {
                line += digits[str[i]][row];
                if (i < str.length - 1) line += ' ';
            }
            lines.push(line);
        }
        return lines;
    }

    // ============================================================
    // 4. ПОЛУЧАЕМ ДАННЫЕ
    // ============================================================
    var weekDay = getDayOfWeek(birthDate);
    var leap = isLeapYear(year) ? 'Да' : 'Нет';
    var age = getAge(birthDate, today);

    var dayLines = renderTwoDigits(day);
    var monthLines = renderTwoDigits(month);
    var yearLines = renderYear(year);

    // ============================================================
    // 5. ВЫВОД В КОНСОЛЬ (КРАСИВАЯ РАМКА)
    // ============================================================
    var width = 50;
    var border = '+' + '-'.repeat(width) + '+';

    console.log(border);
    console.log('|' + ' '.repeat(width) + '|');
    console.log('|          🎂 ДЕНЬ РОЖДЕНИЯ 🎂           |');
    console.log('|' + ' '.repeat(width) + '|');
    console.log('|  Дата: ' + day + '.' + month + '.' + year + '                     |');
    console.log('|  День недели: ' + weekDay + '                 |');
    console.log('|  Високосный год: ' + leap + '                         |');
    console.log('|  Возраст: ' + age + ' лет                           |');
    console.log('|' + ' '.repeat(width) + '|');
    console.log('|    ДЕНЬ      МЕСЯЦ        ГОД                      |');
    console.log('|' + ' '.repeat(width) + '|');

    // Выводим табло построчно (5 строк)
    for (var i = 0; i < 5; i++) {
        var d = dayLines[i] || '   ';
        var m = monthLines[i] || '   ';
        var y = yearLines[i] || '   ';
        // Формируем строку с фиксированными колонками
        var row = '|  ' + d.padEnd(8) + '  ' + m.padEnd(8) + '  ' + y.padEnd(12) + '   |';
        console.log(row);
    }

    console.log('|' + ' '.repeat(width) + '|');
    console.log(border);

    // ============================================================
    // 6. ВЫВОД НА СТРАНИЦУ (ЧЕРЕЗ DOM)
    // ============================================================
    var resultDiv = document.getElementById('result');
    if (resultDiv) {
        // Собираем HTML для трёх колонок
        var dayPre = dayLines.join('\n');
        var monthPre = monthLines.join('\n');
        var yearPre = yearLines.join('\n');

        resultDiv.innerHTML = 
            '<div style="text-align: center; font-size: 20px; color: #fff; margin-bottom: 10px;">🎂 ДЕНЬ РОЖДЕНИЯ 🎂</div>' +
            '<div class="info">' +
                '📅 ' + String(day).padStart(2,'0') + '.' + String(month).padStart(2,'0') + '.' + year + '<br>' +
                '📆 ' + weekDay + '<br>' +
                '📅 Високосный год: ' + leap + '<br>' +
                '🎂 Возраст: ' + age + ' лет' +
            '</div>' +
            '<div class="tablo-grid">' +
                '<div><div class="label">ДЕНЬ</div><pre>' + dayPre + '</pre></div>' +
                '<div><div class="label">МЕСЯЦ</div><pre>' + monthPre + '</pre></div>' +
                '<div><div class="label">ГОД</div><pre>' + yearPre + '</pre></div>' +
            '</div>';
    } else {
        console.warn('Элемент с id="result" не найден на странице.');
    }
</script>
</body>
</html>
