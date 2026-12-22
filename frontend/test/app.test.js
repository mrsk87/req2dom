import { flushPromises, mount } from '@vue/test-utils'
import { afterEach, expect, it, vi } from 'vitest'
import App from '../src/App.vue'
import { drawioUrl } from '../src/utils/files.js'

const diagram = {
  classes: [{ name: 'Cliente', attributes: [{ name: 'nome', type: 'String' }], relationships: [] }],
  layout: { Cliente: { x: 40, y: 40, width: 200, height: 56 } },
  drawio: '<mxfile/>',
  plantuml: '@startuml'
}
const respond = (status, body) => vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(JSON.stringify(body), { status })))

async function submitExample() {
  const wrapper = mount(App)
  await wrapper.find('.link').trigger('click')
  await wrapper.find('form').trigger('submit')
  await flushPromises()
  return wrapper
}

afterEach(() => vi.unstubAllGlobals())

it('sends the requirements and shows the diagram', async () => {
  respond(200, diagram)
  const wrapper = await submitExample()
  const body = JSON.parse(fetch.mock.calls[0][1].body)
  expect(body).toMatchObject({ method: 'spacy', api_key: null })
  expect(body.text).toContain('RF1.')
  expect(wrapper.find('svg').text()).toContain('Cliente')
  await wrapper.find('#format').setValue('plantuml')
  expect(wrapper.find('pre').text()).toBe('@startuml')
})

it('shows the error sent by the server', async () => {
  respond(503, { detail: 'Não foi possível contactar o Ollama.' })
  expect((await submitExample()).find('[role=alert]').text()).toContain('Ollama')
})

it('explains validation errors and network failures', async () => {
  respond(422, { detail: [{ msg: 'too short' }] })
  expect((await submitExample()).find('[role=alert]').text()).toContain('20 000')
  vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError()))
  expect((await submitExample()).find('[role=alert]').text()).toContain('backend')
})

it('forgets the OpenRouter key when another method is chosen', async () => {
  respond(200, { ...diagram, openrouter_key_configured: false })
  const wrapper = mount(App)
  await wrapper.find('.link').trigger('click')
  await wrapper.find('#method').setValue('openrouter')
  await wrapper.find('#api-key').setValue('secret')
  await wrapper.find('#method').setValue('spacy')
  await wrapper.find('form').trigger('submit')
  expect(JSON.parse(fetch.mock.calls.at(-1)[1].body).api_key).toBeNull()
})

it('encodes accents in the draw.io link', () => {
  expect(drawioUrl('<a b="ção"/>')).toBe('https://app.diagrams.net/#R%3Ca%20b%3D%22%C3%A7%C3%A3o%22%2F%3E')
})
