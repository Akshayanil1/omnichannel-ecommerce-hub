import { useState } from 'react';
import { 
  LayoutDashboard, 
  ShoppingCart, 
  Megaphone, 
  Settings, 
  TrendingUp,
  DollarSign,
  Users,
  Activity,
  Bell
} from 'lucide-react';
import { 
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer
} from 'recharts';

const data = [
  { name: 'Mon', revenue: 4000, spend: 2400 },
  { name: 'Tue', revenue: 3000, spend: 1398 },
  { name: 'Wed', revenue: 2000, spend: 9800 },
  { name: 'Thu', revenue: 2780, spend: 3908 },
  { name: 'Fri', revenue: 1890, spend: 4800 },
  { name: 'Sat', revenue: 2390, spend: 3800 },
  { name: 'Sun', revenue: 3490, spend: 4300 },
];

const recentOrders = [
  { id: '#ORD-001', customer: 'Jon Doe', source: 'fb_ad_q4', total: '$199.99', status: 'Fulfilled' },
  { id: '#ORD-002', customer: 'Jane Smith', source: 'organic', total: '$89.50', status: 'Packed' },
  { id: '#ORD-003', customer: 'Mike Johnson', source: 'ig_story', total: '$249.00', status: 'Pending' },
  { id: '#ORD-004', customer: 'Sarah Williams', source: 'fb_ad_q4', total: '$129.99', status: 'Fulfilled' },
];

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  return (
    <div className="app-container">
      {/* Sidebar */}
      <aside className="sidebar glass-panel" style={{ borderRadius: 0, borderTop: 0, borderBottom: 0, borderLeft: 0 }}>
        <div className="flex items-center gap-2 mb-8 px-2">
          <div className="w-8 h-8 rounded-lg flex items-center justify-center" style={{ background: 'var(--accent-primary)' }}>
            <Activity size={20} color="white" />
          </div>
          <h2 className="text-xl font-bold">OmniHub</h2>
        </div>

        <nav className="flex flex-col gap-2 flex-1">
          <div className={`nav-item ${activeTab === 'dashboard' ? 'active' : ''}`} onClick={() => setActiveTab('dashboard')}>
            <LayoutDashboard size={20} />
            <span>Dashboard</span>
          </div>
          <div className={`nav-item ${activeTab === 'orders' ? 'active' : ''}`} onClick={() => setActiveTab('orders')}>
            <ShoppingCart size={20} />
            <span>Orders & Sync</span>
          </div>
          <div className={`nav-item ${activeTab === 'marketing' ? 'active' : ''}`} onClick={() => setActiveTab('marketing')}>
            <Megaphone size={20} />
            <span>Marketing True ROI</span>
          </div>
        </nav>

        <div className="mt-auto">
          <div className="nav-item">
            <Settings size={20} />
            <span>Settings</span>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold">Command Center</h1>
            <p className="text-muted mt-1">Welcome back. Here's what's happening today.</p>
          </div>
          <div className="flex items-center gap-4">
            <button className="glass-panel p-2 rounded-full" style={{ background: 'transparent' }}>
              <Bell size={20} className="text-muted" />
            </button>
            <div className="flex items-center gap-2 glass-panel px-4 py-2 rounded-full">
              <div className="w-6 h-6 rounded-full bg-gradient-to-r from-blue-500 to-purple-500"></div>
              <span className="text-sm font-semibold">Akshay</span>
            </div>
          </div>
        </header>

        {/* Stats Grid */}
        <div className="flex gap-6 mb-8" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))' }}>
          <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.1s' }}>
            <div className="flex justify-between items-start">
              <div>
                <p className="text-muted text-sm font-semibold uppercase tracking-wider">Total Revenue</p>
                <h3 className="stat-value">$24,592.00</h3>
              </div>
              <div className="p-2 rounded-lg" style={{ background: 'rgba(59, 130, 246, 0.1)', color: 'var(--accent-primary)' }}>
                <DollarSign size={24} />
              </div>
            </div>
            <p className="text-sm text-success flex items-center gap-1 mt-2">
              <TrendingUp size={16} /> +12.5% from last week
            </p>
          </div>

          <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.2s' }}>
            <div className="flex justify-between items-start">
              <div>
                <p className="text-muted text-sm font-semibold uppercase tracking-wider">Meta Ad Spend</p>
                <h3 className="stat-value">$4,250.00</h3>
              </div>
              <div className="p-2 rounded-lg" style={{ background: 'rgba(239, 68, 68, 0.1)', color: 'var(--danger)' }}>
                <Megaphone size={24} />
              </div>
            </div>
            <p className="text-sm text-danger flex items-center gap-1 mt-2">
              <TrendingUp size={16} /> +5.2% from last week
            </p>
          </div>

          <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.3s' }}>
            <div className="flex justify-between items-start">
              <div>
                <p className="text-muted text-sm font-semibold uppercase tracking-wider">True CPA</p>
                <h3 className="stat-value">$18.45</h3>
              </div>
              <div className="p-2 rounded-lg" style={{ background: 'rgba(139, 92, 246, 0.1)', color: 'var(--accent-secondary)' }}>
                <Users size={24} />
              </div>
            </div>
            <p className="text-sm text-success flex items-center gap-1 mt-2">
              <TrendingUp size={16} /> -2.4% from last week
            </p>
          </div>
        </div>

        {/* Charts & Tables */}
        <div className="flex gap-6 flex-wrap lg:flex-nowrap">
          {/* Chart Section */}
          <div className="glass-panel p-6 w-full lg:w-2/3 animate-fade-in" style={{ animationDelay: '0.4s' }}>
            <h3 className="text-lg font-bold mb-6">Revenue vs Spend</h3>
            <div style={{ height: '300px', width: '100%' }}>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={data}>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                  <XAxis dataKey="name" stroke="#94a3b8" />
                  <YAxis stroke="#94a3b8" />
                  <Tooltip 
                    contentStyle={{ backgroundColor: 'var(--bg-card)', border: '1px solid var(--border-light)', borderRadius: '8px' }}
                    itemStyle={{ color: '#fff' }}
                  />
                  <Line type="monotone" dataKey="revenue" stroke="var(--accent-primary)" strokeWidth={3} dot={{ r: 4 }} />
                  <Line type="monotone" dataKey="spend" stroke="var(--danger)" strokeWidth={3} dot={{ r: 4 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Recent Orders */}
          <div className="glass-panel p-6 w-full lg:w-1/3 animate-fade-in" style={{ animationDelay: '0.5s', overflowX: 'auto' }}>
            <h3 className="text-lg font-bold mb-6">Recent Shopify Syncs</h3>
            <div className="table-container">
              <table>
                <thead>
                  <tr>
                    <th>Order ID</th>
                    <th>Status</th>
                    <th>Total</th>
                  </tr>
                </thead>
                <tbody>
                  {recentOrders.map((order, idx) => (
                    <tr key={idx}>
                      <td className="font-medium">{order.id}</td>
                      <td>
                        <span className={`badge ${
                          order.status === 'Fulfilled' ? 'badge-success' : 
                          order.status === 'Packed' ? 'badge-pending' : 'badge-danger'
                        }`}>
                          {order.status}
                        </span>
                      </td>
                      <td>{order.total}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
