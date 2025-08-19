import React, { useState } from 'react';
import { Calendar, MapPin, Clock, Plus, Filter } from 'lucide-react';

const Attendance: React.FC = () => {
  const [selectedDate] = useState('Monday, January 15, 2025');

  const attendanceData = [
    {
      id: 1,
      name: 'Sarah Wilson',
      department: 'Design Team',
      checkIn: '09:00 AM',
      checkOut: '05:30 PM',
      location: 'Office',
      status: 'Present',
      avatar: 'SW'
    },
    {
      id: 2,
      name: 'Mike Chen',
      department: 'Development',
      checkIn: '09:45 AM',
      checkOut: '--:--',
      location: 'Remote',
      status: 'Late',
      avatar: 'MC'
    }
  ];

  const upcomingEvents = [
    { type: 'Leave', count: 2, color: 'bg-red-100 text-red-800' },
    { type: 'Team Meeting', time: '2:00 PM', color: 'bg-blue-100 text-blue-800' },
    { type: 'Late Employees', count: 7, color: 'bg-orange-100 text-orange-800' }
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Attendance Dashboard</h1>
        <p className="text-gray-600">{selectedDate}</p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-green-50">
              <div className="h-6 w-6 text-green-600">👥</div>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Present Today</p>
              <p className="text-2xl font-bold text-gray-900">45/48</p>
              <p className="text-sm text-green-600">93.75% Attendance Rate</p>
            </div>
          </div>
        </div>
        <div className="card">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-orange-50">
              <div className="h-6 w-6 text-orange-600">⏰</div>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Late Check-ins</p>
              <p className="text-2xl font-bold text-gray-900">3</p>
              <p className="text-sm text-orange-600">6.25% Late Rate</p>
            </div>
          </div>
        </div>
        <div className="card">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-red-50">
              <div className="h-6 w-6 text-red-600">❌</div>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Absent</p>
              <p className="text-2xl font-bold text-gray-900">2</p>
              <p className="text-sm text-red-600">On Leave: 1, Unplanned: 1</p>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Today's Attendance */}
        <div className="lg:col-span-2 card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Today's Attendance</h3>
            <div className="flex space-x-2">
              <button className="btn-primary flex items-center">
                <Plus className="h-4 w-4 mr-2" />
                Mark Attendance
              </button>
              <button className="btn-secondary flex items-center">
                <Filter className="h-4 w-4 mr-2" />
                Filter
              </button>
            </div>
          </div>
          
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Employee
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Check In
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Check Out
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Location
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Status
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Actions
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {attendanceData.map((record) => (
                  <tr key={record.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <div className="h-10 w-10 rounded-full bg-gray-200 flex items-center justify-center text-sm font-medium text-gray-700">
                          {record.avatar}
                        </div>
                        <div className="ml-4">
                          <div className="text-sm font-medium text-gray-900">{record.name}</div>
                          <div className="text-sm text-gray-500">{record.department}</div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <Clock className="h-4 w-4 text-gray-400 mr-2" />
                        <span className="text-sm text-gray-900">{record.checkIn}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <Clock className="h-4 w-4 text-gray-400 mr-2" />
                        <span className="text-sm text-gray-900">{record.checkOut}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <MapPin className="h-4 w-4 text-gray-400 mr-2" />
                        <span className="text-sm text-gray-900">{record.location}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <span className={`status-badge ${
                        record.status === 'Present' ? 'status-active' : 'status-pending'
                      }`}>
                        {record.status}
                      </span>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <button className="text-gray-400 hover:text-gray-600">
                        <svg className="h-4 w-4" fill="currentColor" viewBox="0 0 20 20">
                          <path d="M10 6a2 2 0 110-4 2 2 0 010 4zM10 12a2 2 0 110-4 2 2 0 010 4zM10 18a2 2 0 110-4 2 2 0 010 4z" />
                        </svg>
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Calendar and Events */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Calendar</h3>
            <button className="text-blue-600 hover:text-blue-700 text-sm font-medium">View All</button>
          </div>
          
          {/* Month Navigation */}
          <div className="flex items-center justify-between mb-4">
            <button className="text-gray-400 hover:text-gray-600">
              <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clipRule="evenodd" />
              </svg>
            </button>
            <span className="text-sm font-medium text-gray-900">January 2025</span>
            <button className="text-gray-400 hover:text-gray-600">
              <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clipRule="evenodd" />
              </svg>
            </button>
          </div>

          {/* Calendar Grid */}
          <div className="grid grid-cols-7 gap-1 mb-4">
            {['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa'].map((day) => (
              <div key={day} className="text-center text-xs font-medium text-gray-500 py-1">
                {day}
              </div>
            ))}
            {Array.from({ length: 6 }, (_, i) => (
              <div key={i} className="text-center text-xs text-gray-400 py-1">
                {i === 0 ? '31' : i < 6 ? i : ''}
              </div>
            ))}
          </div>

          {/* Upcoming Events */}
          <div>
            <h4 className="text-sm font-medium text-gray-900 mb-2">Upcoming Events</h4>
            <div className="space-y-2">
              {upcomingEvents.map((event, index) => (
                <div key={index} className={`px-3 py-2 rounded-lg ${event.color} text-sm`}>
                  <div className="flex items-center">
                    <div className={`w-2 h-2 rounded-full ${event.color.replace('bg-', 'bg-').replace(' text-', '')} mr-2`}></div>
                    {event.count ? `${event.count} Employees on Leave` : event.type}
                    {event.time && ` - ${event.time}`}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Attendance;
