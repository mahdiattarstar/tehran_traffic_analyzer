import psycopg2
import logging

class DBHandler:
    """context manager for data base connection"""
    def __init__(self,data_base):
        self.data_base=data_base
        self.conn=None
        self.cur=None

    def __enter__(self):
        try:
            self.conn=psycopg2.connect(**self.data_base)
            self.cur=self.conn.cursor()
            return self.cur
        
        except Exception as e:
            logging.error(f'Faild to connect to DB: {e}')

    
    def __exit__(self,exc_type,exc_val,exc_tb):
        if exc_type:
            self.conn.rollback()
            logging.error(f'transaction rolled back due to{exc_val}')

        else:
            self.conn.commit()

        self.cur.close()
        self.conn.close()

        return False



    
class RouteRepository:
    def __init__(self,db_config):
        self.db_config=db_config
        
    def get_shared_routes(self):
        with DBHandler(self.db_config) as cur:
            """first,it avaluates shared routes and then returns
            vehicles with thier shared routes and the the number of total vehicles that have passed
            from the routes"""

            cur.execute("""SELECT
                        r.start_point,
                        r.end_point,
                        ARRAY_AGG( v.vehicle_type)AS vehicles,
                        COUNT(t.vehicle_id)AS total_vehicles
                    FROM vehicles v 
                    JOIN traffic_logs t ON v.vehicle_id=t.vehicle_id 
                    JOIN routes r ON  r.route_id=t.route_id
                    GROUP BY r.start_point,r.end_point
                    HAVING COUNT(DISTINCT v.vehicle_type)>1
                    ORDER BY total_vehicles DESC
"""
)
        
            return cur.fetchall()
    














#cur.execute("""SELECT r.start_point,r.end_point,COUNT( l.route_id)AS number_of_passes 
 #                   FROM routes r JOIN traffic_logs l ON  r.route_id=l.route_id 
  #                  GROUP BY r.start_point,r.end_point ORDER BY number_of_passes DESC
#"""
               #     )   
     #   crowd_routes=cur.fetchall()

 #       """first,it assesses the used time for each vehicles and 
  #      it returns the average of pass time for each vehicles"""
   #     cur.execute("""SELECT 
    #                            r.start_point,
     #                           r.end_point,
      #                          AVG(EXTRACT(EPOCH FROM (t.exit_time - t.entry_time))) AS avg_duration_seconds
       #                         FROM routes r
        #                        JOIN traffic_logs t 
         #                       ON r.route_id = t.route_id
          #                      GROUP BY r.start_point,r.end_point
           #                     ORDER BY avg_duration_seconds DESC;""")
       # avg_duration=cur.fetchall()
       # """first,it computes the avarege of pass time and
       #  it returns the vehicles that have unusual speed ,
      #  """
     #  cur.execute("""
     #   WITH avg_times AS 
       #     (SELECT v.vehicle_type,
       #             r.start_point,
      #              r.end_point,AVG(EXTRACT(EPOCH FROM(t.exit_time - t.entry_time)))/ 60 AS avg_duration_minutes 
       #     FROM vehicles v 
       #     JOIN traffic_logs t ON v.vehicle_id=t.vehicle_id 
     #       JOIN routes r ON r.route_id=t.route_id GROUP BY v.vehicle_type,r.start_point,r.end_point)
   #     SELECT 
     #           (SELECT json_agg(row_data)FROM
      #              (SELECT * FROM avg_times ORDER BY avg_duration_minutes LIMIT 3)AS row_data)AS fastest_vehicles,
        #        (SELECT json_agg(row_data)FROM
            #        ( SELECT * FROM avg_times ORDER BY avg_duration_minutes DESC LIMIT 3)AS row_data)AS slowest_vehicles;





        
        




        