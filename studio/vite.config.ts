import {defineConfig} from 'vite';
import {cpSync,mkdirSync,existsSync} from 'node:fs';
import {resolve} from 'node:path';
export default defineConfig({build:{copyPublicDir:false},plugins:[{name:'approved-models-only',closeBundle(){const src=resolve('public/models');if(existsSync(src)){mkdirSync(resolve('dist/models'),{recursive:true});cpSync(src,resolve('dist/models'),{recursive:true});}}}]});
