CREATE TABLE readings (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name VARCHAR(100),
  gender VARCHAR(10),
  birth_date DATE,
  birth_time TIME,
  birth_city VARCHAR(100),
  birth_lat DECIMAL(10,6),
  birth_lng DECIMAL(10,6),
  type VARCHAR(50),
  authority VARCHAR(50),
  profile VARCHAR(10),
  definition VARCHAR(50),
  defined_centers TEXT[],
  active_channels TEXT[],
  conscious_gates INTEGER[],
  unconscious_gates INTEGER[],
  created_at TIMESTAMP DEFAULT NOW()
);

-- 创建索引加速查询
CREATE INDEX idx_readings_created_at ON readings(created_at DESC);
