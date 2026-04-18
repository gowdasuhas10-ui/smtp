import * as React from "react";
import { useState } from "react";
import { 
  Card, 
  CardContent, 
  CardDescription, 
  CardFooter, 
  CardHeader, 
  CardTitle 
} from "./components/ui/card";
import { Button } from "./components/ui/button";
import { Input } from "./components/ui/input";
import { Label } from "./components/ui/label";
import { 
  InputOTP, 
  InputOTPGroup, 
  InputOTPSlot, 
  InputOTPSeparator 
} from "./components/ui/input-otp";
import { Mail, Lock, User, ArrowRight, RefreshCcw, CheckCircle2 } from "lucide-react";
import { motion, AnimatePresence } from "motion/react";
import { Toaster } from "./components/ui/sonner";
import { toast } from "sonner";

type AuthState = "login" | "register" | "verify" | "success";

export default function App() {
  const [authState, setAuthState] = useState<AuthState>("login");
  const [email, setEmail] = useState("");
  const [name, setName] = useState("");
  const [password, setPassword] = useState("");
  const [otp, setOtp] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    // Simulate API call to /auth/login
    setTimeout(() => {
      setIsLoading(false);
      setAuthState("verify");
      toast.success("OTP sent to your email!");
    }, 1500);
  };

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    // Simulate API call to /auth/register
    setTimeout(() => {
      setIsLoading(false);
      setAuthState("verify");
      toast.success("Registration successful! Verify your email.");
    }, 1500);
  };

  const handleVerify = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    // Simulate API call to /auth/verify-otp
    setTimeout(() => {
      setIsLoading(false);
      if (otp.length === 6) {
        setAuthState("success");
        toast.success("Authentication successful!");
      } else {
        toast.error("Invalid OTP. Please try again.");
      }
    }, 1500);
  };

  const resendOtp = () => {
    toast.info("A new OTP has been sent to your email.");
  };

  return (
    <div className="min-h-screen w-full flex items-center justify-center bg-background p-4 relative overflow-hidden">
      {/* Decorative background elements */}
      <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-primary/5 rounded-full blur-3xl animate-pulse" />
      <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-primary/5 rounded-full blur-3xl animate-pulse delay-700" />

      <AnimatePresence mode="wait">
        {authState === "login" && (
          <motion.div
            key="login"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            transition={{ duration: 0.3 }}
            className="w-full max-w-md z-10"
          >
            <Card className="border-border/40 bg-card/80 backdrop-blur-xl shadow-2xl">
              <CardHeader className="space-y-1">
                <CardTitle className="text-2xl font-bold tracking-tight text-center">Welcome back</CardTitle>
                <CardDescription className="text-center">
                  Enter your credentials to access your account
                </CardDescription>
              </CardHeader>
              <form onSubmit={handleLogin}>
                <CardContent className="grid gap-4">
                  <div className="grid gap-2">
                    <Label htmlFor="email">Email</Label>
                    <div className="relative">
                      <Mail className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
                      <Input 
                        id="email" 
                        type="email" 
                        placeholder="m@example.com" 
                        className="pl-10" 
                        required 
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                      />
                    </div>
                  </div>
                  <div className="grid gap-2">
                    <Label htmlFor="password">Password</Label>
                    <div className="relative">
                      <Lock className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
                      <Input 
                        id="password" 
                        type="password" 
                        className="pl-10" 
                        required 
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                      />
                    </div>
                  </div>
                </CardContent>
                <CardFooter className="flex flex-col gap-4">
                  <Button className="w-full" type="submit" disabled={isLoading}>
                    {isLoading ? (
                      <RefreshCcw className="mr-2 h-4 w-4 animate-spin" />
                    ) : (
                      "Login"
                    )}
                  </Button>
                  <div className="text-sm text-center text-muted-foreground">
                    Don't have an account?{" "}
                    <button 
                      type="button"
                      onClick={() => setAuthState("register")} 
                      className="text-primary hover:underline font-medium transition-colors"
                    >
                      Register
                    </button>
                  </div>
                </CardFooter>
              </form>
            </Card>
          </motion.div>
        )}

        {authState === "register" && (
          <motion.div
            key="register"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            transition={{ duration: 0.3 }}
            className="w-full max-w-md z-10"
          >
            <Card className="border-border/40 bg-card/80 backdrop-blur-xl shadow-2xl">
              <CardHeader className="space-y-1">
                <CardTitle className="text-2xl font-bold tracking-tight text-center">Create an account</CardTitle>
                <CardDescription className="text-center">
                  Enter your details to register
                </CardDescription>
              </CardHeader>
              <form onSubmit={handleRegister}>
                <CardContent className="grid gap-4">
                  <div className="grid gap-2">
                    <Label htmlFor="name">Full Name</Label>
                    <div className="relative">
                      <User className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
                      <Input 
                        id="name" 
                        placeholder="John Doe" 
                        className="pl-10" 
                        required 
                        value={name}
                        onChange={(e) => setName(e.target.value)}
                      />
                    </div>
                  </div>
                  <div className="grid gap-2">
                    <Label htmlFor="reg-email">Email</Label>
                    <div className="relative">
                      <Mail className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
                      <Input 
                        id="reg-email" 
                        type="email" 
                        placeholder="m@example.com" 
                        className="pl-10" 
                        required 
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                      />
                    </div>
                  </div>
                  <div className="grid gap-2">
                    <Label htmlFor="reg-password">Password</Label>
                    <div className="relative">
                      <Lock className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
                      <Input 
                        id="reg-password" 
                        type="password" 
                        className="pl-10" 
                        required 
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                      />
                    </div>
                  </div>
                </CardContent>
                <CardFooter className="flex flex-col gap-4">
                  <Button className="w-full" type="submit" disabled={isLoading}>
                    {isLoading ? (
                      <RefreshCcw className="mr-2 h-4 w-4 animate-spin" />
                    ) : (
                      "Register"
                    )}
                  </Button>
                  <div className="text-sm text-center text-muted-foreground">
                    Already have an account?{" "}
                    <button 
                      type="button"
                      onClick={() => setAuthState("login")} 
                      className="text-primary hover:underline font-medium transition-colors"
                    >
                      Login
                    </button>
                  </div>
                </CardFooter>
              </form>
            </Card>
          </motion.div>
        )}

        {authState === "verify" && (
          <motion.div
            key="verify"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            transition={{ duration: 0.3 }}
            className="w-full max-w-md z-10"
          >
            <Card className="border-border/40 bg-card/80 backdrop-blur-xl shadow-2xl">
              <CardHeader className="space-y-1">
                <CardTitle className="text-2xl font-bold tracking-tight text-center">Verify your email</CardTitle>
                <CardDescription className="text-center">
                  We've sent a 6-digit code to <span className="text-foreground font-medium">{email}</span>
                </CardDescription>
              </CardHeader>
              <form onSubmit={handleVerify}>
                <CardContent className="flex flex-col items-center gap-6 py-6">
                  <InputOTP
                    maxLength={6}
                    value={otp}
                    onChange={(value) => setOtp(value)}
                  >
                    <InputOTPGroup>
                      <InputOTPSlot index={0} />
                      <InputOTPSlot index={1} />
                      <InputOTPSlot index={2} />
                    </InputOTPGroup>
                    <InputOTPSeparator />
                    <InputOTPGroup>
                      <InputOTPSlot index={3} />
                      <InputOTPSlot index={4} />
                      <InputOTPSlot index={5} />
                    </InputOTPGroup>
                  </InputOTP>
                  
                  <div className="text-sm text-center text-muted-foreground">
                    Didn't receive a code?{" "}
                    <button 
                      type="button"
                      onClick={resendOtp} 
                      className="text-primary hover:underline font-medium transition-colors flex items-center gap-1 mx-auto"
                    >
                      <RefreshCcw className="h-3 w-3" /> Resend Code
                    </button>
                  </div>
                </CardContent>
                <CardFooter className="flex flex-col gap-3">
                  <Button className="w-full" type="submit" disabled={isLoading || otp.length < 6}>
                    {isLoading ? (
                      <RefreshCcw className="mr-2 h-4 w-4 animate-spin" />
                    ) : (
                      "Verify OTP"
                    )}
                  </Button>
                  <Button 
                    variant="ghost" 
                    className="w-full" 
                    type="button"
                    onClick={() => setAuthState("login")}
                  >
                    Back to login
                  </Button>
                </CardFooter>
              </form>
            </Card>
          </motion.div>
        )}

        {authState === "success" && (
          <motion.div
            key="success"
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ type: "spring", damping: 15 }}
            className="w-full max-w-md z-10"
          >
            <Card className="border-border/40 bg-card/80 backdrop-blur-xl shadow-2xl text-center py-8">
              <CardHeader>
                <div className="mx-auto w-16 h-16 bg-primary/10 rounded-full flex items-center justify-center mb-4">
                  <CheckCircle2 className="h-10 w-10 text-primary" />
                </div>
                <CardTitle className="text-3xl font-bold tracking-tight">Success!</CardTitle>
                <CardDescription className="text-lg mt-2">
                  You have been successfully authenticated.
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-muted-foreground">
                  Welcome back, {name || email}. You can now access your secure dashboard.
                </p>
              </CardContent>
              <CardFooter>
                <Button className="w-full group" size="lg">
                  Go to Dashboard <ArrowRight className="ml-2 h-4 w-4 group-hover:translate-x-1 transition-transform" />
                </Button>
              </CardFooter>
            </Card>
          </motion.div>
        )}
      </AnimatePresence>
      
      <Toaster position="bottom-right" />
    </div>
  );
}