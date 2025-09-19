'use client';

import { useState } from 'react';
import { useParams } from 'next/navigation';
import Link from 'next/link';

export default function ContestPage() {
  const params = useParams();
  const contestId = params?.id;
  
  // Mock data - in a real app this would come from an API
  const contest = {
    id: contestId,
    title: contestId === '1' ? 'Blockchain Basics Challenge' : 'Smart Contract Security',
    description: contestId === '1' 
      ? 'Test your knowledge of blockchain fundamentals including consensus mechanisms, cryptography, and distributed systems.' 
      : 'Identify vulnerabilities in Solidity contracts and propose secure alternatives.',
    problems: [
      {
        id: '1',
        title: 'Problem 1',
        description: 'Implement a basic blockchain structure with blocks and a simple proof-of-work mechanism.',
        difficulty: 'Easy'
      },
      {
        id: '2',
        title: 'Problem 2',
        description: 'Create a smart contract with proper access control and secure state management.',
        difficulty: 'Medium'
      }
    ]
  };

  return (
    <div className="px-4 py-6 sm:px-0">
      <div className="mb-6">
        <Link href="/" className="text-indigo-600 hover:text-indigo-900">
          &larr; Back to contests
        </Link>
      </div>
      
      <div className="bg-white shadow overflow-hidden sm:rounded-lg">
        <div className="px-4 py-5 sm:px-6">
          <h3 className="text-lg leading-6 font-medium text-gray-900">{contest.title}</h3>
          <p className="mt-1 max-w-2xl text-sm text-gray-500">{contest.description}</p>
        </div>
        <div className="border-t border-gray-200">
          <dl>
            <div className="bg-gray-50 px-4 py-5 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6">
              <dt className="text-sm font-medium text-gray-500">Problems</dt>
              <dd className="mt-1 text-sm text-gray-900 sm:mt-0 sm:col-span-2">
                <ul className="border border-gray-200 rounded-md divide-y divide-gray-200">
                  {contest.problems.map((problem) => (
                    <li key={problem.id} className="pl-3 pr-4 py-3 flex items-center justify-between text-sm">
                      <div className="w-0 flex-1 flex items-center">
                        <span className="ml-2 flex-1 w-0 truncate">
                          {problem.title}: {problem.description}
                        </span>
                      </div>
                      <div className="ml-4 flex-shrink-0">
                        <Link 
                          href={`/submit/${problem.id}`} 
                          className="font-medium text-indigo-600 hover:text-indigo-500"
                        >
                          Submit Solution
                        </Link>
                      </div>
                    </li>
                  ))}
                </ul>
              </dd>
            </div>
          </dl>
        </div>
      </div>
    </div>
  );
}