export const site = {
  name: 'Jonathan Hustead',
  title: 'Staff Software Engineer',
  location: 'Jacksonville, Florida',
  url: 'https://jonathanhustead.com',
  tagline:
    'I lead front-end architecture at SS&C Advent, where we build software for investment professionals. I’ve worked on the web for over 20 years.',
  summary: [
    'At Fanatics, I worked on hundreds of sports storefronts. Each team needed its own look, but a change to a shared page layout had to work across all of them.',
    'That same problem comes up in financial software. When two products need a search form, for instance, I want them to share the keyboard behavior. The filters can be completely different.',
    'I work through those decisions with designers and engineers in a prototype. At Advent, I use Razor Class Libraries to share the resulting components across .NET applications.',
  ],
  contactTitle: 'Get in touch',
  links: {
    linkedin: 'https://www.linkedin.com/in/jmhustead',
    github: 'https://github.com/jmhustead81',
    resume: '/docs/Resume_Jonathan_Hustead_Staff_Software_Engineer.pdf?v=editorial1',
  },
  headshot: {
    src: '/images/headshot-640.webp',
    srcSet: '/images/headshot-320.webp 320w, /images/headshot-640.webp 640w',
    sizes: '(max-width: 740px) 8rem, 20rem',
    alt: 'Portrait of Jonathan Hustead',
    width: 640,
    height: 800,
  },
  skills: {
    tools: ['Git', 'Claude Code', 'ChatGPT Codex', 'Google Antigravity'],
    stack: ['.NET 10', 'Tailwind CSS', 'htmx', 'Alpine.js'],
    technical: [
      'Razor Class Libraries',
      'ASP.NET MVC',
      'AngularJS',
      'jQuery',
      'Bootstrap',
      'Kendo UI',
      'Python',
      'PHP',
      'WordPress',
      'Coveo Search',
    ],
    expertise: [
      'Front-end architecture',
      'Design systems',
      'Micro-frontends',
      'Rapid prototyping',
      'Web accessibility',
      'E-commerce Systems',
      'Analytics & SEO',
      'Usability Testing',
    ],
  },
  experience: [
    {
      role: 'Staff Software Engineer',
      company: 'SS&C Advent',
      location: 'Jacksonville, Florida',
      dates: 'August 2018 - Present',
      highlights: [
        'I lead front-end architecture for financial applications. I work with designers to define accessible controls and build them into shared .NET 10 components so a fix can reach every product that uses them.',
        'I also help teams introduce micro-frontends into existing applications while maintaining older screens built with AngularJS and Kendo UI.',
      ],
    },
    {
      role: 'Web Marketing Manager',
      company: 'Optimum Healthcare IT',
      location: 'Jacksonville, Florida',
      dates: 'June 2016 - June 2018',
      highlights: [
        'I worked with the creative director on the company website and employee portal. I built custom WordPress applications in PHP and maintained the front end.',
      ],
    },
    {
      role: 'Senior UI Engineer',
      company: 'Clearsense, LLC',
      location: 'Jacksonville, Florida',
      dates: 'June 2015 - June 2016',
      highlights: [
        'I helped establish the first UI framework at Clearsense. I built interactive prototypes in AngularJS and ASP.NET MVC so executives could try proposed features before committing to development.',
      ],
    },
    {
      role: 'Lead Front-End Developer',
      company: 'Fanatics, Inc.',
      location: 'Jacksonville, Florida',
      dates: 'May 2010 - June 2015',
      highlights: [
        'I led front-end work across hundreds of sports stores. I built shared templates and worked with design and marketing to test new layouts against brand and SEO requirements.',
      ],
    },
  ],
  education: [
    {
      degree: 'Master of Science',
      field: 'Management Information Systems (MIS)',
      school: 'University of Central Florida',
      location: 'Orlando, Florida',
      year: '2007',
    },
    {
      degree: 'Bachelor of Science',
      field: 'Information Technology (IT)',
      school: 'University of Central Florida',
      location: 'Orlando, Florida',
      year: '2005',
    },
  ],
  projects: [
    { title: 'ADCAdmin', image: '/images/projects/adcadmin.webp', org: 'SS&C Advent' },
    { title: 'Advent website', image: '/images/projects/ssc-advent.webp', org: 'SS&C Advent' },
    {
      title: 'Advent Community',
      image: '/images/projects/advent-community.webp',
      org: 'SS&C Advent',
    },
    { title: 'Gate redesign', image: '/images/projects/gate-reskin.webp', org: 'SS&C Advent' },
    { title: 'Gate', image: '/images/projects/gate.webp', org: 'SS&C Advent' },
    { title: 'DCAdmin', image: '/images/projects/dcadmin.webp', org: 'SS&C Advent' },
    {
      title: 'Optimum Healthcare IT Portal',
      image: '/images/projects/optimum-portal.webp',
      org: 'Optimum Healthcare IT',
    },
    {
      title: 'Optimum website',
      image: '/images/projects/optimum.webp',
      org: 'Optimum Healthcare IT',
    },
    {
      title: 'Portfolio Data Admin',
      image: '/images/projects/portfolio-data.webp',
      org: 'SS&C Advent',
    },
    {
      title: 'Skillmarket Consultants',
      image: '/images/projects/skillmarket-consultants.webp',
      org: 'Skillmarket',
    },
    { title: 'Skillmarket', image: '/images/projects/skillmarket.webp', org: 'Skillmarket' },
    { title: 'Status Cloud', image: '/images/projects/status-cloud.webp', org: 'Status' },
    { title: 'Status Center', image: '/images/projects/status-center.webp', org: 'Status' },
    {
      title: 'Service status dashboard',
      image: '/images/projects/status-page.webp',
      org: 'Status',
    },
    {
      title: 'Status page redesign',
      image: '/images/projects/status-page-reskin.webp',
      org: 'Status',
    },
    { title: 'UAHN Dashboard', image: '/images/projects/uahn-dashboard.webp', org: 'Healthcare' },
    { title: 'UCI Dashboard', image: '/images/projects/uci-dashboard.webp', org: 'Healthcare' },
    { title: 'WIT Intranet', image: '/images/projects/wit-intranet.webp', org: 'Enterprise' },
  ],
} as const;

export type Project = (typeof site.projects)[number];
