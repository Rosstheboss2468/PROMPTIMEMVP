export async function POST(req: Request) {
  try {
    const { email, password } = await req.json();

    if (!email || !password) {
      return new Response(
        JSON.stringify({ error: "Email and password are required" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    // Basic email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      return new Response(
        JSON.stringify({ error: "Invalid email format" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    if (password.length < 6) {
      return new Response(
        JSON.stringify({ error: "Password must be at least 6 characters" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    // TODO: In a real application, you would:
    // 1. Check if the email already exists in your database
    // 2. Hash the password (using bcrypt or similar)
    // 3. Store the user in your database
    // 4. Generate a session token or JWT
    // 5. Return the token to the client

    // For now, we'll just return success
    // In production, you'd want to use a database like PostgreSQL, MongoDB, etc.
    // and a library like bcryptjs for password hashing

    console.log("Sign up attempt:", { email }); // Remove in production

    return new Response(
      JSON.stringify({ 
        message: "Account created successfully",
        email 
      }),
      { status: 200, headers: { "Content-Type": "application/json" } }
    );
  } catch (err) {
    console.error("Sign up error:", err);
    return new Response(
      JSON.stringify({ error: "Server error while creating account." }),
      { status: 500, headers: { "Content-Type": "application/json" } }
    );
  }
}

