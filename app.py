




from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError
import os

# Configuración de la app y la base de datos
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo de datos para las tareas
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            'id': self.id,
            'description': self.description,
            'completed': self.completed
        }

# Inicializar la base de datos si no existe
with app.app_context():
    db.create_all()

# Ruta principal: renderiza la SPA
@app.route('/')
def index():
    return render_template('index.html')

# API: obtener todas las tareas
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.order_by(Task.id.desc()).all()
    return jsonify([task.to_dict() for task in tasks])

# API: agregar tarea
@app.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    description = data.get('description', '').strip()
    if not description:
        return jsonify({'error': 'La descripción es obligatoria.'}), 400
    try:
        task = Task(description=description)
        db.session.add(task)
        db.session.commit()
        return jsonify(task.to_dict()), 201
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({'error': 'Error al agregar la tarea.'}), 500

# API: marcar tarea como completada
@app.route('/api/tasks/<int:task_id>/complete', methods=['PUT'])
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    try:
        task.completed = True
        db.session.commit()
        return jsonify(task.to_dict())
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({'error': 'Error al actualizar la tarea.'}), 500

# API: eliminar tarea
@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    try:
        db.session.delete(task)
        db.session.commit()
        return jsonify({'result': 'Tarea eliminada.'})
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({'error': 'Error al eliminar la tarea.'}), 500

# API: editar descripción de tarea
@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    description = data.get('description', '').strip()
    if not description:
        return jsonify({'error': 'La descripción es obligatoria.'}), 400
    try:
        task.description = description
        db.session.commit()
        return jsonify(task.to_dict())
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({'error': 'Error al editar la tarea.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
