export default defineAppConfig({
  ui: {
    colors: {
      primary: 'pink',
      secondary: 'violet',
      success: 'green',
      info: 'blue',
      warning: 'yellow',
      error: 'red',
      neutral: 'saturated-mauve'
    },
    footer: {
      slots: {
        root: 'border-t border-default',
        left: 'text-sm text-muted'
      }
    }
  },
  seo: {
    siteName: 'Portal Dokumentasi Guru SD'
  },
  header: {
    title: '',
    to: '/',
    logo: {
      alt: 'Portal Dokumentasi Guru SD',
      light: '',
      dark: ''
    },
    search: true,
    colorMode: true,
    links: [{
      'icon': 'i-simple-icons-github',
      'to': 'https://github.com/narr07/guru',
      'target': '_blank',
      'aria-label': 'GitHub'
    }]
  },
  footer: {
    credits: `Portal Dokumentasi Guru SD • © ${new Date().getFullYear()}`,
    colorMode: false,
    links: [{
      'icon': 'i-simple-icons-github',
      'to': 'https://github.com/narr07/guru',
      'target': '_blank',
      'aria-label': 'GitHub'
    }]
  },
  toc: {
    title: 'Daftar Isi',
    bottom: {
      links: [{
        icon: 'i-lucide-star',
        label: 'GitHub',
        to: 'https://github.com/narr07/guru',
        target: '_blank'
      }, {
        icon: 'i-lucide-user',
        label: 'narr07',
        to: 'https://permadi.dev',
        target: '_blank'
      }]
    }
  }
})
