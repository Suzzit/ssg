import os
import jinja2

data = {
    'pageTitle': 'newblog'
}

env = jinja2.Environment(loader=jinja2.FileSystemLoader('templates'))

for f in os.listdir('templates'):
    if f in ['base.djhtml', 'footer.djhtml', 'navbar.djhtml']:
        continue
    template = env.get_template(f)
    rendered_output = template.render(data)
    print(rendered_output)
