from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def resume_app():
    if request.method == 'POST':
        
        context = {
            'name': request.form.get('name', 'Riya'),
            'role': request.form.get('role', 'Full Stack Developer'),
            'email': request.form.get('email', 'riya@example.com'),
            'phone': request.form.get('phone', '+123 456 7890'),
            'location': request.form.get('location', 'New York, USA'),
            'github': request.form.get('github', 'github.com/riya'),
            'summary': request.form.get('summary', 'A passionate and detail-oriented developer dedicated to creating intuitive, responsive, and aesthetically pleasing user interfaces.'),
            'company': request.form.get('company', 'TechCorp'),
            'job_title': request.form.get('job_title', 'Software Engineer'),
            'job_duration': request.form.get('job_duration', '2024 - Present'),
            'job_desc': request.form.get('job_desc', 'Developed web applications using Flask, Python, and modern UI frameworks. Optimized database queries, reducing page load times by 30%.'),
            'school': request.form.get('school', 'State University'),
            'degree': request.form.get('degree', 'B.S. in Computer Science'),
            'edu_duration': request.form.get('edu_duration', '2018 - 2022'),
            'skills': request.form.get('skills', 'Python, Flask, HTML5, CSS3, JavaScript, SQL, Git').split(',')
        }
        return render_template('index.html', **context)
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)