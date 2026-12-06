from flask import render_template, jsonify, request, Blueprint
from flask_login import login_required, current_user
from web.extensions import db
from web.models import UserStats
from web.modules.math_questions import generate_math_question
import random
from config import Config as cf

main_blueprint = Blueprint('main', __name__)

FLASHCARDS = cf.FLASHCARDS
WORD_LISTS = cf.WORD_LISTS
TYPING_TEXTS = cf.TYPING_TEXTS


# ── ROUTES ────────────────────────────────────────────────────
# === Rota para carregar a pagina principal  ====
@main_blueprint.route('/')
@login_required
def index():
    return render_template('index.html')


# === Função que acessa a função que gera perguntas e respostas das perguntas de matematica
@main_blueprint.route('/api/math/question')
@login_required
def math_question():
    return jsonify(generate_math_question())


# ===
@main_blueprint.route('/api/flashcards')
@login_required
def flashcards():
    cards = FLASHCARDS.copy()
    random.shuffle(cards)
    return jsonify(cards)


@main_blueprint.route('/api/memory/wordlist')
@login_required
def word_list():
    words = random.choice(WORD_LISTS)
    return jsonify({'words': words, 'duration': 15})


@main_blueprint.route('/api/typing/text')
@login_required
def typing_text():
    return jsonify({'text': random.choice(TYPING_TEXTS)})


@main_blueprint.route('/api/breathing/start')
@login_required
def breathing_start():
    return jsonify({'phases': [
        {'name': 'Inspire', 'duration': 4, 'color': '#4FC3F7'},
        {'name': 'Segure', 'duration': 4, 'color': '#81C784'},
        {'name': 'Expire', 'duration': 6, 'color': '#FF8A65'},
        {'name': 'Pause', 'duration': 2, 'color': '#CE93D8'},
    ], 'cycles': 10})


@main_blueprint.route('/api/sudoku')
@login_required
def sudoku():
    # Simple pre-generated sudoku puzzle
    puzzle = [
        [5,3,0,0,7,0,0,0,0],
        [6,0,0,1,9,5,0,0,0],
        [0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],
        [4,0,0,8,0,3,0,0,1],
        [7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],
        [0,0,0,4,1,9,0,0,5],
        [0,0,0,0,8,0,0,7,9],
    ]
    solution = [
        [5,3,4,6,7,8,9,1,2],
        [6,7,2,1,9,5,3,4,8],
        [1,9,8,3,4,2,5,6,7],
        [8,5,9,7,6,1,4,2,3],
        [4,2,6,8,5,3,7,9,1],
        [7,1,3,9,2,4,8,5,6],
        [9,6,1,5,3,7,2,8,4],
        [2,8,7,4,1,9,6,3,5],
        [3,4,5,2,8,6,1,7,9],
    ]
    return jsonify({'puzzle': puzzle, 'solution': solution})


@main_blueprint.route('/api/creativity/challenge')
@login_required
def creativity_challenge():
    challenges = [
        "Liste 10 usos alternativos para um clipe de papel.",
        "Invente 10 formas de melhorar um guarda-chuva.",
        "Crie 10 nomes para uma startup de tecnologia cognitiva.",
        "Pense em 10 soluções para reduzir a procrastinação.",
        "Imagine 10 formas de tornar o aprendizado mais divertido.",
    ]
    return jsonify({'challenge': random.choice(challenges)})


# === Dados do usuário =====
@main_blueprint.route('/api/stats', methods=['GET'])
@login_required
def get_stats():
    stats = UserStats.query.filter_by(user_id=current_user.id).first()
    if not stats:
        stats = UserStats(user_id=current_user.id)
        db.session.add(stats)
        db.session.commit()
    return jsonify(stats.to_dict())


@main_blueprint.route('/api/stats/save', methods=['POST'])
@login_required
def save_stats():
    data = request.json or {}
    stats = UserStats.query.filter_by(user_id=current_user.id).first()
    if not stats:
        stats = UserStats(user_id=current_user.id)
        db.session.add(stats)

    stats.math_best = data.get('math_best', stats.math_best or 0)
    stats.wpm_best = data.get('wpm_best', stats.wpm_best or 0)
    stats.streak = data.get('streak', stats.streak or 0)
    stats.sessions = data.get('sessions', stats.sessions or 0)
    stats.last_date = data.get('last_date', stats.last_date or "")
    stats.habit_days = data.get('habit_days', stats.habit_days or [])

    db.session.commit()
    return jsonify({'status': 'ok', 'message': 'Progresso salvo!'})
