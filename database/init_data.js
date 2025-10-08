// MongoDB initialization script for AI Support Chatbot
// Run this script to set up initial data and collections

// Use the AI_Support_DB database
use('AI_Support_DB');

// Create users collection with validation
db.createCollection("users", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["name", "email", "password", "created_at"],
      properties: {
        name: {
          bsonType: "string",
          description: "User's full name - required"
        },
        email: {
          bsonType: "string",
          pattern: "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$",
          description: "Valid email address - required"
        },
        password: {
          bsonType: "string",
          description: "Hashed password - required"
        },
        created_at: {
          bsonType: "date",
          description: "Account creation timestamp - required"
        },
        updated_at: {
          bsonType: "date",
          description: "Last update timestamp"
        }
      }
    }
  }
});

// Create chat_history collection with validation
db.createCollection("chat_history", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["user_id", "query", "response", "timestamp"],
      properties: {
        user_id: {
          bsonType: "objectId",
          description: "Reference to user document - required"
        },
        query: {
          bsonType: "string",
          description: "User's question - required"
        },
        response: {
          bsonType: "string",
          description: "AI's response - required"
        },
        timestamp: {
          bsonType: "date",
          description: "Message timestamp - required"
        },
        metadata: {
          bsonType: "object",
          description: "Additional metadata for the chat message"
        }
      }
    }
  }
});

// Create indexes for better performance
db.users.createIndex({ "email": 1 }, { unique: true });
db.users.createIndex({ "created_at": 1 });

db.chat_history.createIndex({ "user_id": 1 });
db.chat_history.createIndex({ "timestamp": -1 });
db.chat_history.createIndex({ "user_id": 1, "timestamp": -1 });

// Insert sample data (optional)
// Sample user (password is 'password123' hashed with bcrypt)
const sampleUser = {
  name: "Sample User",
  email: "sample@example.com",
  password: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqnKnb8fN9FZV6.xUfHgX2y", // password123
  created_at: new Date(),
  updated_at: new Date()
};

// Insert sample user if it doesn't exist
const existingUser = db.users.findOne({ email: sampleUser.email });
if (!existingUser) {
  const userResult = db.users.insertOne(sampleUser);
  print("Sample user created with ID: " + userResult.insertedId);
  
  // Insert sample chat history
  const sampleChats = [
    {
      user_id: userResult.insertedId,
      query: "How can I reset my password?",
      response: "You can reset your password by visiting your account settings and clicking on 'Change Password'. You'll need to enter your current password and then your new password twice for confirmation.",
      timestamp: new Date(Date.now() - 86400000) // 1 day ago
    },
    {
      user_id: userResult.insertedId,
      query: "What are your business hours?",
      response: "Our AI support is available 24/7 to assist you. For human support, our business hours are Monday through Friday, 9 AM to 6 PM EST.",
      timestamp: new Date(Date.now() - 43200000) // 12 hours ago
    },
    {
      user_id: userResult.insertedId,
      query: "How do I update my profile information?",
      response: "To update your profile information, go to your user profile page and click on 'Edit Profile'. You can update your name, email, and other personal information there.",
      timestamp: new Date() // Now
    }
  ];
  
  db.chat_history.insertMany(sampleChats);
  print("Sample chat history created");
} else {
  print("Sample user already exists");
}

// Create additional indexes for text search (optional)
db.chat_history.createIndex(
  { "query": "text", "response": "text" },
  { name: "chat_text_search" }
);

print("Database initialization completed successfully!");

// Display collection stats
print("\n=== Collection Statistics ===");
print("Users collection:");
printjson(db.users.stats());
print("\nChat history collection:");
printjson(db.chat_history.stats());