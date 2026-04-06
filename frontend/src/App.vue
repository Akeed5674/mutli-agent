<template>
  <div class="flex h-screen bg-slate-50 font-sans text-slate-900 overflow-hidden">
    
    <aside class="w-64 bg-slate-950 text-slate-300 flex flex-col shadow-2xl z-20">
      <div class="p-6 flex items-center gap-3 border-b border-slate-800">
        <div class="p-2 bg-indigo-600 rounded-lg">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 10l-2 1m0 0l-2-1m2 1v2.5M20 7l-2 1m2-1l-2-1m2 1v2.5M14 4l-2-1-2 1M4 7l2-1M4 7l2 1M4 7v2.5M12 21l-2-1m2 1l2-1m-2 1v-2.5M6 18l-2-1v-2.5M18 18l2-1v-2.5"></path></svg>
        </div>
        <div>
          <h2 class="text-lg font-bold text-white tracking-tight">Open-Agent</h2>
          <p class="text-[10px] uppercase tracking-widest font-semibold text-slate-500">Triage Center</p>
        </div>
      </div>
      
      <nav class="flex-1 px-4 py-6 space-y-2">
        <button 
          @click="currentTab = 'dashboard'"
          :class="currentTab === 'dashboard' ? 'bg-indigo-500/10 text-indigo-400 border border-indigo-500/20' : 'hover:bg-slate-900 text-slate-300 border border-transparent'"
          class="w-full flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-colors text-left">
          <svg class="w-5 h-5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z"></path></svg>
          Live Dashboard
        </button>
        <button 
          @click="currentTab = 'archive'"
          :class="currentTab === 'archive' ? 'bg-indigo-500/10 text-indigo-400 border border-indigo-500/20' : 'hover:bg-slate-900 text-slate-300 border border-transparent'"
          class="w-full flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-colors text-left">
          <svg class="w-5 h-5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
          Ticket Archive
        </button>
        <button 
          @click="currentTab = 'clients'"
          :class="currentTab === 'clients' ? 'bg-indigo-500/10 text-indigo-400 border border-indigo-500/20' : 'hover:bg-slate-900 text-slate-300 border border-transparent'"
          class="w-full flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-colors text-left">
          <svg class="w-5 h-5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path></svg>
          Client Database
        </button>
        <button 
          @click="currentTab = 'settings'"
          :class="currentTab === 'settings' ? 'bg-indigo-500/10 text-indigo-400 border border-indigo-500/20' : 'hover:bg-slate-900 text-slate-300 border border-transparent'"
          class="w-full flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-colors text-left">
          <svg class="w-5 h-5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
          System Settings
        </button>
      </nav>
      
      <div class="p-6 border-t border-slate-800">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center text-slate-300 font-bold border border-slate-700">
            AV
          </div>
          <div>
            <p class="text-sm font-bold text-white">Admin User</p>
            <p class="text-xs text-emerald-400 font-medium">● Online</p>
          </div>
        </div>
      </div>
    </aside>

    <main class="flex-1 flex flex-col overflow-hidden">
      
      <header class="bg-white border-b border-slate-200 h-20 px-8 flex items-center justify-between shrink-0">
        <div>
          <h1 class="text-2xl font-extrabold text-slate-900 tracking-tight">{{ pageTitle }}</h1>
        </div>
        
        <div class="flex items-center gap-4">
          <button 
            v-if="currentTab === 'dashboard'"
            @click="generateTestTraffic" 
            :disabled="isGenerating"
            class="px-4 py-2 bg-slate-900 hover:bg-slate-800 text-white rounded-lg text-sm font-bold transition-all shadow-md disabled:opacity-50 flex items-center gap-2">
            <svg v-if="isGenerating" class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
            {{ isGenerating ? 'Injecting Payloads...' : 'Simulate Demo Traffic' }}
          </button>
          <button 
            v-if="currentTab === 'clients'"
            class="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg text-sm font-bold transition-all shadow-md flex items-center gap-2">
            + Add New Client
          </button>
        </div>
      </header>

      <div class="flex-1 overflow-y-auto p-8">
        
        <div v-if="currentTab === 'dashboard'">
          <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
            <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center gap-4">
              <div class="p-4 bg-indigo-50 text-indigo-600 rounded-xl">
                <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
              </div>
              <div>
                <h4 class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Active Queues</h4>
                <span class="text-3xl font-black text-slate-900">{{ tickets.length }}</span>
              </div>
            </div>

            <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center gap-4 relative overflow-hidden">
              <div class="absolute top-0 left-0 w-1 h-full bg-red-500"></div>
              <div class="p-4 bg-red-50 text-red-600 rounded-xl">
                <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path></svg>
              </div>
              <div>
                <h4 class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Escalations</h4>
                <span class="text-3xl font-black text-red-600">{{ criticalCount }}</span>
              </div>
            </div>

            <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center gap-4">
              <div class="p-4 bg-emerald-50 text-emerald-600 rounded-xl">
                <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.828 14.828a4 4 0 01-5.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
              </div>
              <div>
                <h4 class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Global Health</h4>
                <span class="text-xl font-black text-emerald-600 tracking-wide">{{ overallSentiment }}</span>
              </div>
            </div>

            <div class="bg-slate-900 text-white p-6 rounded-2xl flex flex-col justify-center gap-3 shadow-lg border border-slate-800 relative overflow-hidden">
               <div class="absolute -right-6 -top-6 w-24 h-24 bg-indigo-500 rounded-full opacity-10 blur-xl"></div>
              <div class="flex items-center justify-between mb-1">
                <span class="text-xs font-bold text-slate-400 uppercase tracking-widest">Network</span>
                <span class="text-[10px] bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 px-2 py-0.5 rounded text-center font-bold tracking-wider animate-pulse">SYNCED</span>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-2 h-2 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]"></div>
                <span class="text-sm font-medium text-slate-300">DB Shard 1:</span>
                <span class="text-sm text-emerald-400 font-bold ml-auto">99.9%</span>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-2 h-2 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]"></div>
                <span class="text-sm font-medium text-slate-300">Tailscale VPN:</span>
                <span class="text-sm text-emerald-400 font-bold ml-auto">SECURE</span>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-1 xl:grid-cols-3 gap-8">
            <div class="xl:col-span-2 flex flex-col gap-5">
              <div class="flex items-center justify-between mb-2">
                <h3 class="text-lg font-bold text-slate-800">Live Ticket Stream</h3>
                <div class="flex gap-2">
                  <span class="px-3 py-1 bg-white border border-slate-200 rounded-lg text-xs font-bold text-slate-600 shadow-sm cursor-pointer hover:bg-slate-50">All</span>
                  <span class="px-3 py-1 bg-transparent border border-transparent rounded-lg text-xs font-bold text-slate-500 cursor-pointer hover:bg-slate-200">Critical Only</span>
                </div>
              </div>

              <div v-if="tickets.length === 0" class="text-center py-20 bg-white rounded-2xl border border-slate-200 border-dashed">
                <svg class="mx-auto h-12 w-12 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"></path></svg>
                <h3 class="mt-2 text-sm font-semibold text-slate-900">Awaiting Payload</h3>
                <p class="mt-1 text-sm text-slate-500">Use the demo button to inject traffic.</p>
              </div>

              <div v-for="ticket in tickets" :key="ticket.id" class="bg-white rounded-2xl shadow-sm border border-slate-200 p-6 flex flex-col gap-4 hover:shadow-md transition-shadow relative overflow-hidden group">
                <div :class="getQueueBorder(ticket.assigned_queue)" class="absolute top-0 left-0 w-1 h-full"></div>
                
                <div class="flex justify-between items-start">
                  <div>
                    <div class="flex items-center gap-3 mb-1">
                      <span class="font-extrabold text-slate-900 text-lg">{{ ticket.name }}</span>
                      <span v-if="ticket.is_vip" class="px-2 py-0.5 rounded text-[10px] font-black bg-amber-100 text-amber-800 border border-amber-200 uppercase tracking-widest">
                        VIP
                      </span>
                    </div>
                    <span class="text-xs text-slate-500 font-medium">{{ ticket.email }}</span>
                  </div>
                  
                  <div :class="getQueueStyle(ticket.assigned_queue)" class="px-3 py-1.5 rounded-lg text-[10px] font-black uppercase tracking-widest shadow-sm">
                    {{ formatQueue(ticket.assigned_queue) }}
                  </div>
                </div>

                <p class="text-slate-700 text-sm leading-relaxed bg-slate-50 p-4 rounded-xl border border-slate-100 font-mono text-[13px]">{{ ticket.message }}</p>

                <div class="flex items-center justify-between pt-2 border-t border-slate-100">
                  <div class="text-[11px] font-bold flex items-center gap-1.5 uppercase tracking-widest">
                    <span class="text-slate-400">Analysis:</span>
                    <span :class="ticket.sentiment === 'negative' ? 'text-red-500' : 'text-emerald-500'">
                      {{ ticket.sentiment }}
                    </span>
                  </div>
                  <div class="flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                    <button class="px-3 py-1.5 bg-white border border-slate-200 text-slate-600 rounded text-xs font-bold hover:bg-slate-50">Assign</button>
                    <button class="px-3 py-1.5 bg-indigo-600 text-white rounded text-xs font-bold hover:bg-indigo-700">Resolve</button>
                  </div>
                </div>
              </div>
            </div>

            <div class="xl:col-span-1">
              <h3 class="text-lg font-bold text-slate-800 mb-6">Agent Fleet Status</h3>
              
              <div class="flex flex-col gap-4">
                <div v-for="agent in agents" :key="agent.name" class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
                  <div class="flex justify-between items-center mb-3">
                    <div class="flex items-center gap-2">
                      <div :class="agent.status === 'Active' ? 'bg-indigo-500' : 'bg-slate-300'" class="w-2 h-2 rounded-full"></div>
                      <span class="font-bold text-slate-900 text-sm">{{ agent.name }}</span>
                    </div>
                    <span class="text-[10px] font-black text-slate-400 uppercase tracking-widest">{{ agent.cpu }} CPU</span>
                  </div>
                  <p class="text-xs text-slate-500 mb-3">{{ agent.task }}</p>
                  <div class="w-full bg-slate-100 rounded-full h-1.5">
                    <div :class="agent.status === 'Active' ? 'bg-indigo-500' : 'bg-slate-300'" class="h-1.5 rounded-full transition-all duration-1000" :style="`width: ${agent.cpu}`"></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-if="currentTab === 'archive'" class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
          <div class="p-6 border-b border-slate-100 flex items-center justify-between">
            <h3 class="text-lg font-bold text-slate-800">Historical Ticket Logs</h3>
            <input type="text" placeholder="Search archive..." class="px-4 py-2 border border-slate-200 rounded-lg text-sm w-64 focus:outline-none focus:border-indigo-500" />
          </div>
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="bg-slate-50 text-slate-500 text-xs uppercase tracking-widest font-bold">
                <th class="p-4 border-b border-slate-200">Ticket ID</th>
                <th class="p-4 border-b border-slate-200">Client Name</th>
                <th class="p-4 border-b border-slate-200">Resolution</th>
                <th class="p-4 border-b border-slate-200">Date Closed</th>
              </tr>
            </thead>
            <tbody>
              <tr class="hover:bg-slate-50 transition-colors">
                <td class="p-4 border-b border-slate-100 text-sm font-bold text-slate-700">#TK-8042</td>
                <td class="p-4 border-b border-slate-100 text-sm text-slate-600">Sarah Jenkins</td>
                <td class="p-4 border-b border-slate-100 text-sm text-emerald-600 font-semibold">Resolved by Agent</td>
                <td class="p-4 border-b border-slate-100 text-sm text-slate-500">2026-04-01</td>
              </tr>
              <tr class="hover:bg-slate-50 transition-colors">
                <td class="p-4 border-b border-slate-100 text-sm font-bold text-slate-700">#TK-8041</td>
                <td class="p-4 border-b border-slate-100 text-sm text-slate-600">Marcus Reed</td>
                <td class="p-4 border-b border-slate-100 text-sm text-red-600 font-semibold">Escalated to Human</td>
                <td class="p-4 border-b border-slate-100 text-sm text-slate-500">2026-03-29</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div v-if="currentTab === 'clients'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-start gap-4 hover:shadow-md transition-shadow cursor-pointer">
            <div class="w-12 h-12 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center font-bold text-lg">AV</div>
            <div>
              <h3 class="font-bold text-slate-900 text-lg">Alex Vance</h3>
              <p class="text-sm text-slate-500 mb-2">alex.vance@corporate.com</p>
              <span class="px-2 py-0.5 rounded text-[10px] font-black bg-amber-100 text-amber-800 border border-amber-200 uppercase tracking-widest">VIP CLIENT</span>
            </div>
          </div>
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-start gap-4 hover:shadow-md transition-shadow cursor-pointer">
            <div class="w-12 h-12 rounded-full bg-slate-100 text-slate-600 flex items-center justify-center font-bold text-lg">SJ</div>
            <div>
              <h3 class="font-bold text-slate-900 text-lg">Sarah Jenkins</h3>
              <p class="text-sm text-slate-500 mb-2">s.jenkins@retail.com</p>
              <span class="px-2 py-0.5 rounded text-[10px] font-black bg-slate-100 text-slate-600 border border-slate-200 uppercase tracking-widest">STANDARD</span>
            </div>
          </div>
        </div>

        <div v-if="currentTab === 'settings'" class="max-w-2xl bg-white rounded-2xl border border-slate-200 shadow-sm p-8">
          <h3 class="text-lg font-bold text-slate-800 mb-6">Multi-Agent Configuration</h3>
          <form class="space-y-6">
            <div>
              <label class="block text-sm font-bold text-slate-700 mb-2">Routing Threshold (Sentiment Score)</label>
              <input type="range" min="0" max="100" value="75" class="w-full accent-indigo-600" />
              <div class="flex justify-between text-xs text-slate-400 mt-1 font-bold uppercase tracking-wider">
                <span>Forgiving</span>
                <span>Strict</span>
              </div>
            </div>
            <div>
              <label class="block text-sm font-bold text-slate-700 mb-2">Fallback Webhook URL</label>
              <input type="text" value="https://api.internal.network/v1/escalation" class="w-full px-4 py-2 border border-slate-200 rounded-lg text-sm focus:outline-none focus:border-indigo-500 font-mono" />
            </div>
            <div class="flex items-center gap-3 pt-4">
              <button type="button" class="px-6 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg text-sm font-bold transition-all shadow-md">Save Configuration</button>
              <button type="button" class="px-6 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg text-sm font-bold transition-all">Reboot Agents</button>
            </div>
          </form>
        </div>

      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, onUnmounted } from 'vue'

const currentTab = ref('dashboard')
const tickets = ref([])
const isGenerating = ref(false)
let pollingInterval

const pageTitle = computed(() => {
  const titles = {
    'dashboard': 'System Overview',
    'archive': 'Ticket Archive',
    'clients': 'Client Database',
    'settings': 'System Settings'
  }
  return titles[currentTab.value]
})

const agents = ref([
  { name: 'NLP-Sentiment-Node', task: 'Awaiting webhook payload...', status: 'Idle', cpu: '2%' },
  { name: 'DB-Routing-Engine', task: 'Cross-referencing client IDs', status: 'Active', cpu: '45%' },
  { name: 'Auto-Responder-Gen', task: 'Drafting resolution templates', status: 'Active', cpu: '78%' }
])

const fetchTickets = async () => {
  if (currentTab.value !== 'dashboard') return
  try {
    const response = await fetch('http://localhost:5000/api/dashboard')
    if (response.ok) {
      const data = await response.json()
      tickets.value = data
    }
  } catch (error) {}
}

const criticalCount = computed(() => {
  return tickets.value.filter(t => t.assigned_queue === 'CRITICAL_ESCALATION').length
})

const overallSentiment = computed(() => {
  if (tickets.value.length === 0) return 'NOMINAL'
  const negativeCount = tickets.value.filter(t => t.sentiment === 'negative').length
  return (negativeCount / tickets.value.length) > 0.5 ? 'WARNING' : 'STABLE'
})

const getQueueStyle = (queue) => {
  const styles = {
    'CRITICAL_ESCALATION': 'bg-red-50 text-red-700 border border-red-200',
    'HIGH_PRIORITY': 'bg-orange-50 text-orange-700 border border-orange-200',
    'STANDARD_QUEUE': 'bg-indigo-50 text-indigo-700 border border-indigo-200'
  }
  return styles[queue] || 'bg-slate-100 text-slate-800'
}

const getQueueBorder = (queue) => {
  if (queue === 'CRITICAL_ESCALATION') return 'bg-red-500'
  if (queue === 'HIGH_PRIORITY') return 'bg-orange-500'
  return 'bg-indigo-500'
}

const formatQueue = (queue) => {
  if (!queue) return 'UNKNOWN'
  return queue.replace('_', ' ')
}

const generateTestTraffic = async () => {
  isGenerating.value = true
  
  agents.value[0].status = 'Active'
  agents.value[0].cpu = '92%'
  agents.value[0].task = 'Processing batch payloads...'

  const demoTickets = [
    { email: 'alex.vance@corporate.com', message: 'The server integration is completely failing! I am losing money!' },
    { email: 's.jenkins@retail.com', message: 'Can I get a copy of my last invoice when you have a moment?' },
    { email: 'ceo@techmeedigital.com', message: 'My dashboard is broken again. This is unacceptable!' }
  ]
  
  for (const t of demoTickets) {
    try {
      await fetch('http://localhost:5000/api/tickets', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(t)
      })
      await new Promise(r => setTimeout(r, 600)) 
    } catch(e) {}
  }
  
  await fetchTickets()
  
  agents.value[0].status = 'Idle'
  agents.value[0].cpu = '4%'
  agents.value[0].task = 'Awaiting webhook payload...'
  
  isGenerating.value = false
}

onMounted(() => {
  fetchTickets()
  pollingInterval = setInterval(fetchTickets, 3000)
})

onUnmounted(() => {
  clearInterval(pollingInterval)
})
</script>