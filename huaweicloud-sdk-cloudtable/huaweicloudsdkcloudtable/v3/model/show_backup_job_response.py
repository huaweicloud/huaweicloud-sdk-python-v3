# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowBackupJobResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'job_id': 'str',
        'type': 'str',
        'job_name': 'str',
        'backup_scope': 'str',
        'start_time': 'str',
        'interval_days': 'int',
        'backup_count': 'int',
        'retention_count': 'int',
        'description': 'str',
        'is_enabled': 'bool',
        'create_time': 'str',
        'update_time': 'str',
        'error_msg': 'str',
        'last_task_id': 'str',
        'last_execute_time': 'str',
        'next_execute_time': 'str',
        'database_objects': 'list[BackupDatabaseObject]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'job_id': 'job_id',
        'type': 'type',
        'job_name': 'job_name',
        'backup_scope': 'backup_scope',
        'start_time': 'start_time',
        'interval_days': 'interval_days',
        'backup_count': 'backup_count',
        'retention_count': 'retention_count',
        'description': 'description',
        'is_enabled': 'is_enabled',
        'create_time': 'create_time',
        'update_time': 'update_time',
        'error_msg': 'error_msg',
        'last_task_id': 'last_task_id',
        'last_execute_time': 'last_execute_time',
        'next_execute_time': 'next_execute_time',
        'database_objects': 'database_objects',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, job_id=None, type=None, job_name=None, backup_scope=None, start_time=None, interval_days=None, backup_count=None, retention_count=None, description=None, is_enabled=None, create_time=None, update_time=None, error_msg=None, last_task_id=None, last_execute_time=None, next_execute_time=None, database_objects=None, x_request_id=None):
        r"""ShowBackupJobResponse

        The model defined in huaweicloud sdk

        :param job_id: **参数解释**：任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。
        :type job_id: str
        :param type: **参数解释**：任务类型。 **取值范围**： - SCHEDULED：定时任务 - ONE_TIME：即时任务
        :type type: str
        :param job_name: **参数解释**：任务名称。 **取值范围**：不涉及
        :type job_name: str
        :param backup_scope: **参数解释**：备份范围，由database_objects的形态推导。 **取值范围**： - CLUSTER：备份整个集群 - DATABASE：备份指定数据库 - TABLES：备份指定的库表
        :type backup_scope: str
        :param start_time: **参数解释**：首次执行时间。 **取值范围**：符合date-time格式的UTC时间，入参按yyyy-MM-dd&#39;T&#39;HH:mm:ss&#39;Z&#39;解析。
        :type start_time: str
        :param interval_days: **参数解释**：执行间隔天数。 **取值范围**：1-999。
        :type interval_days: int
        :param backup_count: **参数解释**：已备份数量。 **取值范围**：大于等于0的整数。
        :type backup_count: int
        :param retention_count: **参数解释**：保留数量，仅对该任务生成的备份生效。 **取值范围**：1-100。
        :type retention_count: int
        :param description: **参数解释**：任务描述。 **取值范围**：长度为0-255个字符。
        :type description: str
        :param is_enabled: **参数解释**：任务启用状态。 **取值范围**： - true：任务已启动 - false：任务未启动
        :type is_enabled: bool
        :param create_time: **参数解释**：创建时间。 **取值范围**：符合date-time格式的UTC时间。
        :type create_time: str
        :param update_time: **参数解释**：更新时间。 **取值范围**：符合date-time格式的UTC时间。
        :type update_time: str
        :param error_msg: **参数解释**：最近一次执行失败的原因。 **取值范围**：长度为1-255个字符。
        :type error_msg: str
        :param last_task_id: **参数解释**：最近执行的任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。
        :type last_task_id: str
        :param last_execute_time: **参数解释**：上次执行时间。 **取值范围**：符合date-time格式的UTC时间。
        :type last_execute_time: str
        :param next_execute_time: **参数解释**：下次执行时间。 **取值范围**：符合date-time格式的UTC时间。
        :type next_execute_time: str
        :param database_objects: **参数解释**：任务配置的数据库对象列表。 **取值范围**：不涉及。
        :type database_objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._job_id = None
        self._type = None
        self._job_name = None
        self._backup_scope = None
        self._start_time = None
        self._interval_days = None
        self._backup_count = None
        self._retention_count = None
        self._description = None
        self._is_enabled = None
        self._create_time = None
        self._update_time = None
        self._error_msg = None
        self._last_task_id = None
        self._last_execute_time = None
        self._next_execute_time = None
        self._database_objects = None
        self._x_request_id = None
        self.discriminator = None

        self.job_id = job_id
        self.type = type
        self.job_name = job_name
        if backup_scope is not None:
            self.backup_scope = backup_scope
        if start_time is not None:
            self.start_time = start_time
        if interval_days is not None:
            self.interval_days = interval_days
        if backup_count is not None:
            self.backup_count = backup_count
        if retention_count is not None:
            self.retention_count = retention_count
        if description is not None:
            self.description = description
        self.is_enabled = is_enabled
        self.create_time = create_time
        self.update_time = update_time
        if error_msg is not None:
            self.error_msg = error_msg
        if last_task_id is not None:
            self.last_task_id = last_task_id
        if last_execute_time is not None:
            self.last_execute_time = last_execute_time
        if next_execute_time is not None:
            self.next_execute_time = next_execute_time
        if database_objects is not None:
            self.database_objects = database_objects
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def job_id(self):
        r"""Gets the job_id of this ShowBackupJobResponse.

        **参数解释**：任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。

        :return: The job_id of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        r"""Sets the job_id of this ShowBackupJobResponse.

        **参数解释**：任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。

        :param job_id: The job_id of this ShowBackupJobResponse.
        :type job_id: str
        """
        self._job_id = job_id

    @property
    def type(self):
        r"""Gets the type of this ShowBackupJobResponse.

        **参数解释**：任务类型。 **取值范围**： - SCHEDULED：定时任务 - ONE_TIME：即时任务

        :return: The type of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ShowBackupJobResponse.

        **参数解释**：任务类型。 **取值范围**： - SCHEDULED：定时任务 - ONE_TIME：即时任务

        :param type: The type of this ShowBackupJobResponse.
        :type type: str
        """
        self._type = type

    @property
    def job_name(self):
        r"""Gets the job_name of this ShowBackupJobResponse.

        **参数解释**：任务名称。 **取值范围**：不涉及

        :return: The job_name of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._job_name

    @job_name.setter
    def job_name(self, job_name):
        r"""Sets the job_name of this ShowBackupJobResponse.

        **参数解释**：任务名称。 **取值范围**：不涉及

        :param job_name: The job_name of this ShowBackupJobResponse.
        :type job_name: str
        """
        self._job_name = job_name

    @property
    def backup_scope(self):
        r"""Gets the backup_scope of this ShowBackupJobResponse.

        **参数解释**：备份范围，由database_objects的形态推导。 **取值范围**： - CLUSTER：备份整个集群 - DATABASE：备份指定数据库 - TABLES：备份指定的库表

        :return: The backup_scope of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._backup_scope

    @backup_scope.setter
    def backup_scope(self, backup_scope):
        r"""Sets the backup_scope of this ShowBackupJobResponse.

        **参数解释**：备份范围，由database_objects的形态推导。 **取值范围**： - CLUSTER：备份整个集群 - DATABASE：备份指定数据库 - TABLES：备份指定的库表

        :param backup_scope: The backup_scope of this ShowBackupJobResponse.
        :type backup_scope: str
        """
        self._backup_scope = backup_scope

    @property
    def start_time(self):
        r"""Gets the start_time of this ShowBackupJobResponse.

        **参数解释**：首次执行时间。 **取值范围**：符合date-time格式的UTC时间，入参按yyyy-MM-dd'T'HH:mm:ss'Z'解析。

        :return: The start_time of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this ShowBackupJobResponse.

        **参数解释**：首次执行时间。 **取值范围**：符合date-time格式的UTC时间，入参按yyyy-MM-dd'T'HH:mm:ss'Z'解析。

        :param start_time: The start_time of this ShowBackupJobResponse.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def interval_days(self):
        r"""Gets the interval_days of this ShowBackupJobResponse.

        **参数解释**：执行间隔天数。 **取值范围**：1-999。

        :return: The interval_days of this ShowBackupJobResponse.
        :rtype: int
        """
        return self._interval_days

    @interval_days.setter
    def interval_days(self, interval_days):
        r"""Sets the interval_days of this ShowBackupJobResponse.

        **参数解释**：执行间隔天数。 **取值范围**：1-999。

        :param interval_days: The interval_days of this ShowBackupJobResponse.
        :type interval_days: int
        """
        self._interval_days = interval_days

    @property
    def backup_count(self):
        r"""Gets the backup_count of this ShowBackupJobResponse.

        **参数解释**：已备份数量。 **取值范围**：大于等于0的整数。

        :return: The backup_count of this ShowBackupJobResponse.
        :rtype: int
        """
        return self._backup_count

    @backup_count.setter
    def backup_count(self, backup_count):
        r"""Sets the backup_count of this ShowBackupJobResponse.

        **参数解释**：已备份数量。 **取值范围**：大于等于0的整数。

        :param backup_count: The backup_count of this ShowBackupJobResponse.
        :type backup_count: int
        """
        self._backup_count = backup_count

    @property
    def retention_count(self):
        r"""Gets the retention_count of this ShowBackupJobResponse.

        **参数解释**：保留数量，仅对该任务生成的备份生效。 **取值范围**：1-100。

        :return: The retention_count of this ShowBackupJobResponse.
        :rtype: int
        """
        return self._retention_count

    @retention_count.setter
    def retention_count(self, retention_count):
        r"""Sets the retention_count of this ShowBackupJobResponse.

        **参数解释**：保留数量，仅对该任务生成的备份生效。 **取值范围**：1-100。

        :param retention_count: The retention_count of this ShowBackupJobResponse.
        :type retention_count: int
        """
        self._retention_count = retention_count

    @property
    def description(self):
        r"""Gets the description of this ShowBackupJobResponse.

        **参数解释**：任务描述。 **取值范围**：长度为0-255个字符。

        :return: The description of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowBackupJobResponse.

        **参数解释**：任务描述。 **取值范围**：长度为0-255个字符。

        :param description: The description of this ShowBackupJobResponse.
        :type description: str
        """
        self._description = description

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this ShowBackupJobResponse.

        **参数解释**：任务启用状态。 **取值范围**： - true：任务已启动 - false：任务未启动

        :return: The is_enabled of this ShowBackupJobResponse.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this ShowBackupJobResponse.

        **参数解释**：任务启用状态。 **取值范围**： - true：任务已启动 - false：任务未启动

        :param is_enabled: The is_enabled of this ShowBackupJobResponse.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def create_time(self):
        r"""Gets the create_time of this ShowBackupJobResponse.

        **参数解释**：创建时间。 **取值范围**：符合date-time格式的UTC时间。

        :return: The create_time of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this ShowBackupJobResponse.

        **参数解释**：创建时间。 **取值范围**：符合date-time格式的UTC时间。

        :param create_time: The create_time of this ShowBackupJobResponse.
        :type create_time: str
        """
        self._create_time = create_time

    @property
    def update_time(self):
        r"""Gets the update_time of this ShowBackupJobResponse.

        **参数解释**：更新时间。 **取值范围**：符合date-time格式的UTC时间。

        :return: The update_time of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._update_time

    @update_time.setter
    def update_time(self, update_time):
        r"""Sets the update_time of this ShowBackupJobResponse.

        **参数解释**：更新时间。 **取值范围**：符合date-time格式的UTC时间。

        :param update_time: The update_time of this ShowBackupJobResponse.
        :type update_time: str
        """
        self._update_time = update_time

    @property
    def error_msg(self):
        r"""Gets the error_msg of this ShowBackupJobResponse.

        **参数解释**：最近一次执行失败的原因。 **取值范围**：长度为1-255个字符。

        :return: The error_msg of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._error_msg

    @error_msg.setter
    def error_msg(self, error_msg):
        r"""Sets the error_msg of this ShowBackupJobResponse.

        **参数解释**：最近一次执行失败的原因。 **取值范围**：长度为1-255个字符。

        :param error_msg: The error_msg of this ShowBackupJobResponse.
        :type error_msg: str
        """
        self._error_msg = error_msg

    @property
    def last_task_id(self):
        r"""Gets the last_task_id of this ShowBackupJobResponse.

        **参数解释**：最近执行的任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。

        :return: The last_task_id of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._last_task_id

    @last_task_id.setter
    def last_task_id(self, last_task_id):
        r"""Sets the last_task_id of this ShowBackupJobResponse.

        **参数解释**：最近执行的任务ID。 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。

        :param last_task_id: The last_task_id of this ShowBackupJobResponse.
        :type last_task_id: str
        """
        self._last_task_id = last_task_id

    @property
    def last_execute_time(self):
        r"""Gets the last_execute_time of this ShowBackupJobResponse.

        **参数解释**：上次执行时间。 **取值范围**：符合date-time格式的UTC时间。

        :return: The last_execute_time of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._last_execute_time

    @last_execute_time.setter
    def last_execute_time(self, last_execute_time):
        r"""Sets the last_execute_time of this ShowBackupJobResponse.

        **参数解释**：上次执行时间。 **取值范围**：符合date-time格式的UTC时间。

        :param last_execute_time: The last_execute_time of this ShowBackupJobResponse.
        :type last_execute_time: str
        """
        self._last_execute_time = last_execute_time

    @property
    def next_execute_time(self):
        r"""Gets the next_execute_time of this ShowBackupJobResponse.

        **参数解释**：下次执行时间。 **取值范围**：符合date-time格式的UTC时间。

        :return: The next_execute_time of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._next_execute_time

    @next_execute_time.setter
    def next_execute_time(self, next_execute_time):
        r"""Sets the next_execute_time of this ShowBackupJobResponse.

        **参数解释**：下次执行时间。 **取值范围**：符合date-time格式的UTC时间。

        :param next_execute_time: The next_execute_time of this ShowBackupJobResponse.
        :type next_execute_time: str
        """
        self._next_execute_time = next_execute_time

    @property
    def database_objects(self):
        r"""Gets the database_objects of this ShowBackupJobResponse.

        **参数解释**：任务配置的数据库对象列表。 **取值范围**：不涉及。

        :return: The database_objects of this ShowBackupJobResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        """
        return self._database_objects

    @database_objects.setter
    def database_objects(self, database_objects):
        r"""Sets the database_objects of this ShowBackupJobResponse.

        **参数解释**：任务配置的数据库对象列表。 **取值范围**：不涉及。

        :param database_objects: The database_objects of this ShowBackupJobResponse.
        :type database_objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        """
        self._database_objects = database_objects

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ShowBackupJobResponse.

        :return: The x_request_id of this ShowBackupJobResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ShowBackupJobResponse.

        :param x_request_id: The x_request_id of this ShowBackupJobResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ShowBackupJobResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ShowBackupJobResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
