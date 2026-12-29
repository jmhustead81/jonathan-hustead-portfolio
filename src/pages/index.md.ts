import { site } from '../data/site';

export function GET() {
  const lines = [
    '# ' + site.name,
    site.title + ' in ' + site.location,
    site.tagline,
    ...site.summary,
    '## Experience',
    'Current stack: ' + site.skills.stack.join(', '),
    'Development tools: ' + site.skills.tools.join(', '),
    ...site.experience.flatMap((job) => [
      '### ' + job.company,
      job.role + ' (' + job.dates + ')',
      ...job.highlights,
    ]),
    '## Education',
    ...site.education.map((e) => [e.degree, e.field, e.school, e.year].join(', ')),
    '## Links',
    '[SignalDesk live demo](' + site.links.signaldesk + ') · [Source code](' + site.links.signaldeskSource + ')',
    '[Work](' + site.url + '/#work)',
    '[Résumé](' + site.url + site.links.resume + ')',
    '[Contact](' + site.url + '/#contact)',
    '[LinkedIn](' + site.links.linkedin + ')',
    '[GitHub](' + site.links.github + ')',
  ];
  return new Response(lines.join('\n\n') + '\n', {
    headers: { 'Content-Type': 'text/markdown; charset=utf-8' },
  });
}
