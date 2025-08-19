import React from 'react';
import { Users, UserCheck, CheckCircle, Clock } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const Dashboard: React.FC = () => {
  const summaryCards = [
    {
      title: 'Total Employees',
      value: '40',
      icon: Users,
      color: 'text-blue-600',
      bgColor: 'bg-blue-50'
    },
    {
      title: 'Total Managers',
      value: '2',
      icon: UserCheck,
      color: 'text-purple-600',
      bgColor: 'bg-purple-50'
    },
    {
      title: 'Attendance Rate',
      value: '95.2%',
      icon: CheckCircle,
      color: 'text-green-600',
      bgColor: 'bg-green-50'
    },
    {
      title: 'Pending Reviews',
      value: '24',
      icon: Clock,
      color: 'text-orange-600',
      bgColor: 'bg-orange-50'
    }
  ];

  const attendanceData = [
    { day: 'Sun', attendance: 38 },
    { day: 'Mon', attendance: 40 },
    { day: 'Tue', attendance: 35 },
    { day: 'Wed', attendance: 40 },
    { day: 'Thu', attendance: 40 },
    { day: 'Fri', attendance: 37 },
    { day: 'Sat', attendance: 40 }
  ];

  const recentActivities = [
    {
      name: 'Mike Johnson',
      action: 'Marked in Attendance',
      time: '2 hours ago',
      avatar: 'MJ'
    },
    {
      name: 'Sarah Williams',
      action: 'Added Review for Steve Smith',
      time: '4 hours ago',
      avatar: 'SW'
    },
    {
      name: 'David Chen',
      action: 'Received warning from Manager',
      time: '6 hours ago',
      avatar: 'DC'
    }
  ];

  const pendingReviews = [
    {
      name: 'Robert Smith',
      for: 'Steve Smith',
      avatar: 'RS'
    },
    {
      name: 'Emma Davis',
      for: 'Mike Johnson',
      avatar: 'ED'
    }
  ];

  const activeEmployees = [
    {
      name: 'John Smith',
      department: 'Construction',
      status: 'On Duty',
      statusColor: 'bg-green-100 text-green-800',
      avatar: 'JS'
    },
    {
      name: 'Sarah Johnson',
      department: 'Maintenance',
      status: 'On Break',
      statusColor: 'bg-orange-100 text-orange-800',
      avatar: 'SJ'
    }
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard Overview</h1>
        <p className="text-gray-600">Welcome back, John</p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {summaryCards.map((card) => {
          const Icon = card.icon;
          return (
            <div key={card.title} className="card">
              <div className="flex items-center">
                <div className={`p-3 rounded-lg ${card.bgColor}`}>
                  <Icon className={`h-6 w-6 ${card.color}`} />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">{card.title}</p>
                  <p className="text-2xl font-bold text-gray-900">{card.value}</p>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Performance Trends */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Performance Trends</h3>
            <select className="text-sm border border-gray-300 rounded-lg px-3 py-1">
              <option>This month</option>
            </select>
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={attendanceData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="attendance" fill="#3B82F6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Attendance Summary */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Attendance Summary</h3>
            <select className="text-sm border border-gray-300 rounded-lg px-3 py-1">
              <option>Last 7 days</option>
            </select>
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={attendanceData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="attendance" fill="#10B981" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Recent Activities */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Activities</h3>
          <div className="space-y-4">
            {recentActivities.map((activity, index) => (
              <div key={index} className="flex items-start space-x-3">
                <div className="h-8 w-8 rounded-full bg-gray-200 flex items-center justify-center text-sm font-medium text-gray-700">
                  {activity.avatar}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900">{activity.name}</p>
                  <p className="text-sm text-gray-600">{activity.action}</p>
                  <p className="text-xs text-gray-500">{activity.time}</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Pending Reviews */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Pending Reviews</h3>
          <div className="space-y-4">
            {pendingReviews.map((review, index) => (
              <div key={index} className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className="h-8 w-8 rounded-full bg-gray-200 flex items-center justify-center text-sm font-medium text-gray-700">
                    {review.avatar}
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-900">{review.name}</p>
                    <p className="text-sm text-gray-600">for {review.for}</p>
                  </div>
                </div>
                <button className="btn-primary text-xs py-1 px-3">Review</button>
              </div>
            ))}
          </div>
        </div>

        {/* Active Employees */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Active Employees</h3>
          <div className="space-y-4">
            {activeEmployees.map((employee, index) => (
              <div key={index} className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className="h-8 w-8 rounded-full bg-gray-200 flex items-center justify-center text-sm font-medium text-gray-700">
                    {employee.avatar}
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-900">{employee.name}</p>
                    <p className="text-sm text-gray-600">{employee.department}</p>
                  </div>
                </div>
                <div className="flex items-center space-x-2">
                  <span className={`status-badge ${employee.statusColor}`}>
                    {employee.status}
                  </span>
                  <button className="text-gray-400 hover:text-gray-600">
                    <svg className="h-4 w-4" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M10 6a2 2 0 110-4 2 2 0 010 4zM10 12a2 2 0 110-4 2 2 0 010 4zM10 18a2 2 0 110-4 2 2 0 010 4z" />
                    </svg>
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
