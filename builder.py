import pathlib
import os
import jinja2

data = {
    'pageTitle': 'newblog'
}

env = jinja2.Environment(loader=jinja2.FileSystemLoader('templates'))

root_dir = pathlib.Path(__file__).resolve().parent.parent

for f in os.listdir('templates'):
    if f in ['base.djhtml', 'footer.djhtml', 'navbar.djhtml']:
        continue
    template = env.get_template(f)
    rendered_output = template.render(data)

    output_path = pathlib.Path.joinpath(root_dir, 'blog', f)
    with open(output_path, 'w') as output_file:
        output_file.write(rendered_output)
