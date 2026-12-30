# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class StatementRecord:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'workspace_id': 'str',
        'endpoint_id': 'str',
        'session_id': 'str',
        'database_name': 'str',
        'statement_content': 'str',
        'dpu_duration': 'str',
        'duration': 'str',
        'dpu_cost': 'str',
        'status': 'str',
        'user_name': 'str',
        'create_time': 'datetime',
        'start_time': 'datetime',
        'finish_time': 'datetime',
        'tuple_processed': 'int',
        'statement_type': 'str',
        'statement_name': 'str',
        'wait_timeout': 'int',
        'max_retry_times': 'int',
        'priority': 'int',
        'is_maintain_statement': 'bool',
        'error': 'ErrorMessage'
    }

    attribute_map = {
        'id': 'id',
        'workspace_id': 'workspace_id',
        'endpoint_id': 'endpoint_id',
        'session_id': 'session_id',
        'database_name': 'database_name',
        'statement_content': 'statement_content',
        'dpu_duration': 'dpu_duration',
        'duration': 'duration',
        'dpu_cost': 'dpu_cost',
        'status': 'status',
        'user_name': 'user_name',
        'create_time': 'create_time',
        'start_time': 'start_time',
        'finish_time': 'finish_time',
        'tuple_processed': 'tuple_processed',
        'statement_type': 'statement_type',
        'statement_name': 'statement_name',
        'wait_timeout': 'wait_timeout',
        'max_retry_times': 'max_retry_times',
        'priority': 'priority',
        'is_maintain_statement': 'is_maintain_statement',
        'error': 'error'
    }

    def __init__(self, id=None, workspace_id=None, endpoint_id=None, session_id=None, database_name=None, statement_content=None, dpu_duration=None, duration=None, dpu_cost=None, status=None, user_name=None, create_time=None, start_time=None, finish_time=None, tuple_processed=None, statement_type=None, statement_name=None, wait_timeout=None, max_retry_times=None, priority=None, is_maintain_statement=None, error=None):
        r"""StatementRecord

        The model defined in huaweicloud sdk

        :param id: **参数解释**：Sql执行StatementID。 **取值范围**：不涉及。
        :type id: str
        :param workspace_id: **参数解释**：工作空间ID。 **取值范围**：长度为1~36的英文字母、数字和中划线的组合。 
        :type workspace_id: str
        :param endpoint_id: **参数解释**：端点ID。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、连字符。
        :type endpoint_id: str
        :param session_id: **参数解释**：Session的ID。 **取值范围**：长度为1~36个字符，支持大小写英文字母、数字、连字符。
        :type session_id: str
        :param database_name: **参数解释**：数据库名称。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。
        :type database_name: str
        :param statement_content: **参数解释**：sql脚本内容。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。
        :type statement_content: str
        :param dpu_duration: **参数解释**：dpu时。 **取值范围**：不涉及。
        :type dpu_duration: str
        :param duration: **参数解释**：执行时长。 **取值范围**：不涉及。
        :type duration: str
        :param dpu_cost: **参数解释**：费用。 **取值范围**：不涉及。
        :type dpu_cost: str
        :param status: **参数解释**：Sql执行状态。 **取值范围**：   - CANCELED：取消。   - FAILED：失败。   - SUCCESSFUL：成功。   - RUNNING：运行中。   - SUBMITTED：提交。   - ERROR：错误。
        :type status: str
        :param user_name: **参数解释**：用户名称。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、下划线。
        :type user_name: str
        :param create_time: **参数解释**：sql创建时间，用于记录sql语句创建时间。 **取值范围**：unix时间戳，单位为毫秒。
        :type create_time: datetime
        :param start_time: **参数解释**：sql执行开始时间，时间戳，单位：毫秒。 **取值范围**：不涉及。
        :type start_time: datetime
        :param finish_time: **参数解释**：sql执行结束时间，时间戳，单位：毫秒。 **取值范围**：不涉及。
        :type finish_time: datetime
        :param tuple_processed: **参数解释**：已处理行数，仅JOB类型返回，SQL类型返回null。 **取值范围**：不涉及。
        :type tuple_processed: int
        :param statement_type: **参数解释**：作业类型（SQL/JOB）。 **取值范围**：SQL、JOB。
        :type statement_type: str
        :param statement_name: **参数解释**：作业名称。 **取值范围**：不涉及。
        :type statement_name: str
        :param wait_timeout: **参数解释**：sql作业排队超时时间（秒）。 **取值范围**：不涉及。
        :type wait_timeout: int
        :param max_retry_times: **参数解释**：sql作业排队最大重试次数。 **取值范围**：不涉及。
        :type max_retry_times: int
        :param priority: **参数解释**：sql作业所属会话的优先级。 **取值范围**：不涉及。
        :type priority: int
        :param is_maintain_statement: **参数解释**：是否为运维通道执行的SQL记录。 **取值范围**：  - true：运维通道执行的SQL。  - false：非运维通道（API调用、控制台）执行的SQL。
        :type is_maintain_statement: bool
        :param error: 
        :type error: :class:`huaweicloudsdkaidatalake.v2.ErrorMessage`
        """
        
        

        self._id = None
        self._workspace_id = None
        self._endpoint_id = None
        self._session_id = None
        self._database_name = None
        self._statement_content = None
        self._dpu_duration = None
        self._duration = None
        self._dpu_cost = None
        self._status = None
        self._user_name = None
        self._create_time = None
        self._start_time = None
        self._finish_time = None
        self._tuple_processed = None
        self._statement_type = None
        self._statement_name = None
        self._wait_timeout = None
        self._max_retry_times = None
        self._priority = None
        self._is_maintain_statement = None
        self._error = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if workspace_id is not None:
            self.workspace_id = workspace_id
        if endpoint_id is not None:
            self.endpoint_id = endpoint_id
        if session_id is not None:
            self.session_id = session_id
        if database_name is not None:
            self.database_name = database_name
        if statement_content is not None:
            self.statement_content = statement_content
        if dpu_duration is not None:
            self.dpu_duration = dpu_duration
        if duration is not None:
            self.duration = duration
        if dpu_cost is not None:
            self.dpu_cost = dpu_cost
        if status is not None:
            self.status = status
        if user_name is not None:
            self.user_name = user_name
        if create_time is not None:
            self.create_time = create_time
        if start_time is not None:
            self.start_time = start_time
        if finish_time is not None:
            self.finish_time = finish_time
        if tuple_processed is not None:
            self.tuple_processed = tuple_processed
        if statement_type is not None:
            self.statement_type = statement_type
        if statement_name is not None:
            self.statement_name = statement_name
        if wait_timeout is not None:
            self.wait_timeout = wait_timeout
        if max_retry_times is not None:
            self.max_retry_times = max_retry_times
        if priority is not None:
            self.priority = priority
        if is_maintain_statement is not None:
            self.is_maintain_statement = is_maintain_statement
        if error is not None:
            self.error = error

    @property
    def id(self):
        r"""Gets the id of this StatementRecord.

        **参数解释**：Sql执行StatementID。 **取值范围**：不涉及。

        :return: The id of this StatementRecord.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this StatementRecord.

        **参数解释**：Sql执行StatementID。 **取值范围**：不涉及。

        :param id: The id of this StatementRecord.
        :type id: str
        """
        self._id = id

    @property
    def workspace_id(self):
        r"""Gets the workspace_id of this StatementRecord.

        **参数解释**：工作空间ID。 **取值范围**：长度为1~36的英文字母、数字和中划线的组合。 

        :return: The workspace_id of this StatementRecord.
        :rtype: str
        """
        return self._workspace_id

    @workspace_id.setter
    def workspace_id(self, workspace_id):
        r"""Sets the workspace_id of this StatementRecord.

        **参数解释**：工作空间ID。 **取值范围**：长度为1~36的英文字母、数字和中划线的组合。 

        :param workspace_id: The workspace_id of this StatementRecord.
        :type workspace_id: str
        """
        self._workspace_id = workspace_id

    @property
    def endpoint_id(self):
        r"""Gets the endpoint_id of this StatementRecord.

        **参数解释**：端点ID。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、连字符。

        :return: The endpoint_id of this StatementRecord.
        :rtype: str
        """
        return self._endpoint_id

    @endpoint_id.setter
    def endpoint_id(self, endpoint_id):
        r"""Sets the endpoint_id of this StatementRecord.

        **参数解释**：端点ID。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、连字符。

        :param endpoint_id: The endpoint_id of this StatementRecord.
        :type endpoint_id: str
        """
        self._endpoint_id = endpoint_id

    @property
    def session_id(self):
        r"""Gets the session_id of this StatementRecord.

        **参数解释**：Session的ID。 **取值范围**：长度为1~36个字符，支持大小写英文字母、数字、连字符。

        :return: The session_id of this StatementRecord.
        :rtype: str
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this StatementRecord.

        **参数解释**：Session的ID。 **取值范围**：长度为1~36个字符，支持大小写英文字母、数字、连字符。

        :param session_id: The session_id of this StatementRecord.
        :type session_id: str
        """
        self._session_id = session_id

    @property
    def database_name(self):
        r"""Gets the database_name of this StatementRecord.

        **参数解释**：数据库名称。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。

        :return: The database_name of this StatementRecord.
        :rtype: str
        """
        return self._database_name

    @database_name.setter
    def database_name(self, database_name):
        r"""Sets the database_name of this StatementRecord.

        **参数解释**：数据库名称。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。

        :param database_name: The database_name of this StatementRecord.
        :type database_name: str
        """
        self._database_name = database_name

    @property
    def statement_content(self):
        r"""Gets the statement_content of this StatementRecord.

        **参数解释**：sql脚本内容。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。

        :return: The statement_content of this StatementRecord.
        :rtype: str
        """
        return self._statement_content

    @statement_content.setter
    def statement_content(self, statement_content):
        r"""Sets the statement_content of this StatementRecord.

        **参数解释**：sql脚本内容。 **取值范围**：长度为1~256个字符，支持大小写英文字母、数字、下划线。

        :param statement_content: The statement_content of this StatementRecord.
        :type statement_content: str
        """
        self._statement_content = statement_content

    @property
    def dpu_duration(self):
        r"""Gets the dpu_duration of this StatementRecord.

        **参数解释**：dpu时。 **取值范围**：不涉及。

        :return: The dpu_duration of this StatementRecord.
        :rtype: str
        """
        return self._dpu_duration

    @dpu_duration.setter
    def dpu_duration(self, dpu_duration):
        r"""Sets the dpu_duration of this StatementRecord.

        **参数解释**：dpu时。 **取值范围**：不涉及。

        :param dpu_duration: The dpu_duration of this StatementRecord.
        :type dpu_duration: str
        """
        self._dpu_duration = dpu_duration

    @property
    def duration(self):
        r"""Gets the duration of this StatementRecord.

        **参数解释**：执行时长。 **取值范围**：不涉及。

        :return: The duration of this StatementRecord.
        :rtype: str
        """
        return self._duration

    @duration.setter
    def duration(self, duration):
        r"""Sets the duration of this StatementRecord.

        **参数解释**：执行时长。 **取值范围**：不涉及。

        :param duration: The duration of this StatementRecord.
        :type duration: str
        """
        self._duration = duration

    @property
    def dpu_cost(self):
        r"""Gets the dpu_cost of this StatementRecord.

        **参数解释**：费用。 **取值范围**：不涉及。

        :return: The dpu_cost of this StatementRecord.
        :rtype: str
        """
        return self._dpu_cost

    @dpu_cost.setter
    def dpu_cost(self, dpu_cost):
        r"""Sets the dpu_cost of this StatementRecord.

        **参数解释**：费用。 **取值范围**：不涉及。

        :param dpu_cost: The dpu_cost of this StatementRecord.
        :type dpu_cost: str
        """
        self._dpu_cost = dpu_cost

    @property
    def status(self):
        r"""Gets the status of this StatementRecord.

        **参数解释**：Sql执行状态。 **取值范围**：   - CANCELED：取消。   - FAILED：失败。   - SUCCESSFUL：成功。   - RUNNING：运行中。   - SUBMITTED：提交。   - ERROR：错误。

        :return: The status of this StatementRecord.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this StatementRecord.

        **参数解释**：Sql执行状态。 **取值范围**：   - CANCELED：取消。   - FAILED：失败。   - SUCCESSFUL：成功。   - RUNNING：运行中。   - SUBMITTED：提交。   - ERROR：错误。

        :param status: The status of this StatementRecord.
        :type status: str
        """
        self._status = status

    @property
    def user_name(self):
        r"""Gets the user_name of this StatementRecord.

        **参数解释**：用户名称。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、下划线。

        :return: The user_name of this StatementRecord.
        :rtype: str
        """
        return self._user_name

    @user_name.setter
    def user_name(self, user_name):
        r"""Sets the user_name of this StatementRecord.

        **参数解释**：用户名称。 **取值范围**：长度为1~64个字符，支持大小写英文字母、数字、下划线。

        :param user_name: The user_name of this StatementRecord.
        :type user_name: str
        """
        self._user_name = user_name

    @property
    def create_time(self):
        r"""Gets the create_time of this StatementRecord.

        **参数解释**：sql创建时间，用于记录sql语句创建时间。 **取值范围**：unix时间戳，单位为毫秒。

        :return: The create_time of this StatementRecord.
        :rtype: datetime
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this StatementRecord.

        **参数解释**：sql创建时间，用于记录sql语句创建时间。 **取值范围**：unix时间戳，单位为毫秒。

        :param create_time: The create_time of this StatementRecord.
        :type create_time: datetime
        """
        self._create_time = create_time

    @property
    def start_time(self):
        r"""Gets the start_time of this StatementRecord.

        **参数解释**：sql执行开始时间，时间戳，单位：毫秒。 **取值范围**：不涉及。

        :return: The start_time of this StatementRecord.
        :rtype: datetime
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this StatementRecord.

        **参数解释**：sql执行开始时间，时间戳，单位：毫秒。 **取值范围**：不涉及。

        :param start_time: The start_time of this StatementRecord.
        :type start_time: datetime
        """
        self._start_time = start_time

    @property
    def finish_time(self):
        r"""Gets the finish_time of this StatementRecord.

        **参数解释**：sql执行结束时间，时间戳，单位：毫秒。 **取值范围**：不涉及。

        :return: The finish_time of this StatementRecord.
        :rtype: datetime
        """
        return self._finish_time

    @finish_time.setter
    def finish_time(self, finish_time):
        r"""Sets the finish_time of this StatementRecord.

        **参数解释**：sql执行结束时间，时间戳，单位：毫秒。 **取值范围**：不涉及。

        :param finish_time: The finish_time of this StatementRecord.
        :type finish_time: datetime
        """
        self._finish_time = finish_time

    @property
    def tuple_processed(self):
        r"""Gets the tuple_processed of this StatementRecord.

        **参数解释**：已处理行数，仅JOB类型返回，SQL类型返回null。 **取值范围**：不涉及。

        :return: The tuple_processed of this StatementRecord.
        :rtype: int
        """
        return self._tuple_processed

    @tuple_processed.setter
    def tuple_processed(self, tuple_processed):
        r"""Sets the tuple_processed of this StatementRecord.

        **参数解释**：已处理行数，仅JOB类型返回，SQL类型返回null。 **取值范围**：不涉及。

        :param tuple_processed: The tuple_processed of this StatementRecord.
        :type tuple_processed: int
        """
        self._tuple_processed = tuple_processed

    @property
    def statement_type(self):
        r"""Gets the statement_type of this StatementRecord.

        **参数解释**：作业类型（SQL/JOB）。 **取值范围**：SQL、JOB。

        :return: The statement_type of this StatementRecord.
        :rtype: str
        """
        return self._statement_type

    @statement_type.setter
    def statement_type(self, statement_type):
        r"""Sets the statement_type of this StatementRecord.

        **参数解释**：作业类型（SQL/JOB）。 **取值范围**：SQL、JOB。

        :param statement_type: The statement_type of this StatementRecord.
        :type statement_type: str
        """
        self._statement_type = statement_type

    @property
    def statement_name(self):
        r"""Gets the statement_name of this StatementRecord.

        **参数解释**：作业名称。 **取值范围**：不涉及。

        :return: The statement_name of this StatementRecord.
        :rtype: str
        """
        return self._statement_name

    @statement_name.setter
    def statement_name(self, statement_name):
        r"""Sets the statement_name of this StatementRecord.

        **参数解释**：作业名称。 **取值范围**：不涉及。

        :param statement_name: The statement_name of this StatementRecord.
        :type statement_name: str
        """
        self._statement_name = statement_name

    @property
    def wait_timeout(self):
        r"""Gets the wait_timeout of this StatementRecord.

        **参数解释**：sql作业排队超时时间（秒）。 **取值范围**：不涉及。

        :return: The wait_timeout of this StatementRecord.
        :rtype: int
        """
        return self._wait_timeout

    @wait_timeout.setter
    def wait_timeout(self, wait_timeout):
        r"""Sets the wait_timeout of this StatementRecord.

        **参数解释**：sql作业排队超时时间（秒）。 **取值范围**：不涉及。

        :param wait_timeout: The wait_timeout of this StatementRecord.
        :type wait_timeout: int
        """
        self._wait_timeout = wait_timeout

    @property
    def max_retry_times(self):
        r"""Gets the max_retry_times of this StatementRecord.

        **参数解释**：sql作业排队最大重试次数。 **取值范围**：不涉及。

        :return: The max_retry_times of this StatementRecord.
        :rtype: int
        """
        return self._max_retry_times

    @max_retry_times.setter
    def max_retry_times(self, max_retry_times):
        r"""Sets the max_retry_times of this StatementRecord.

        **参数解释**：sql作业排队最大重试次数。 **取值范围**：不涉及。

        :param max_retry_times: The max_retry_times of this StatementRecord.
        :type max_retry_times: int
        """
        self._max_retry_times = max_retry_times

    @property
    def priority(self):
        r"""Gets the priority of this StatementRecord.

        **参数解释**：sql作业所属会话的优先级。 **取值范围**：不涉及。

        :return: The priority of this StatementRecord.
        :rtype: int
        """
        return self._priority

    @priority.setter
    def priority(self, priority):
        r"""Sets the priority of this StatementRecord.

        **参数解释**：sql作业所属会话的优先级。 **取值范围**：不涉及。

        :param priority: The priority of this StatementRecord.
        :type priority: int
        """
        self._priority = priority

    @property
    def is_maintain_statement(self):
        r"""Gets the is_maintain_statement of this StatementRecord.

        **参数解释**：是否为运维通道执行的SQL记录。 **取值范围**：  - true：运维通道执行的SQL。  - false：非运维通道（API调用、控制台）执行的SQL。

        :return: The is_maintain_statement of this StatementRecord.
        :rtype: bool
        """
        return self._is_maintain_statement

    @is_maintain_statement.setter
    def is_maintain_statement(self, is_maintain_statement):
        r"""Sets the is_maintain_statement of this StatementRecord.

        **参数解释**：是否为运维通道执行的SQL记录。 **取值范围**：  - true：运维通道执行的SQL。  - false：非运维通道（API调用、控制台）执行的SQL。

        :param is_maintain_statement: The is_maintain_statement of this StatementRecord.
        :type is_maintain_statement: bool
        """
        self._is_maintain_statement = is_maintain_statement

    @property
    def error(self):
        r"""Gets the error of this StatementRecord.

        :return: The error of this StatementRecord.
        :rtype: :class:`huaweicloudsdkaidatalake.v2.ErrorMessage`
        """
        return self._error

    @error.setter
    def error(self, error):
        r"""Sets the error of this StatementRecord.

        :param error: The error of this StatementRecord.
        :type error: :class:`huaweicloudsdkaidatalake.v2.ErrorMessage`
        """
        self._error = error

    def to_dict(self):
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
        if not isinstance(other, StatementRecord):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
