from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/profile', methods=['POST'])
def profile():
    name = request.form['name']
    role = request.form['role']
    email = request.form['email']
    bio = request.form['bio']
    skills = request.form['skills']
    github = request.form['github']
    linkedin = request.form['linkedin']
    image_url = request.form['image_url']

    skills_list = [skill.strip() for skill in skills.split(',')]

    return render_template(
        'profile.html',
        name=name,
        role=role,
        email=email,
        bio=bio,
        skills=skills_list,
        github=github,
        linkedin=linkedin,
        image_url=image_url
    )

if __name__ == '__main__':
    app.run(debug=True)