# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateAutoSqlLimitingReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cpu_usage': 'int',
        'active_sessions': 'int',
        'condition': 'str',
        'duration': 'int',
        'start_time': 'str',
        'end_time': 'str',
        'session_allow': 'int',
        'user': 'list[str]',
        'db': 'list[str]',
        'clear_time': 'int',
        'is_keyword': 'bool',
        'max_concurrency': 'int',
        'retain_sql_rule': 'bool',
        'kill_session_switch': 'bool'
    }

    attribute_map = {
        'cpu_usage': 'cpu_usage',
        'active_sessions': 'active_sessions',
        'condition': 'condition',
        'duration': 'duration',
        'start_time': 'start_time',
        'end_time': 'end_time',
        'session_allow': 'session_allow',
        'user': 'user',
        'db': 'db',
        'clear_time': 'clear_time',
        'is_keyword': 'is_keyword',
        'max_concurrency': 'max_concurrency',
        'retain_sql_rule': 'retain_sql_rule',
        'kill_session_switch': 'kill_session_switch'
    }

    def __init__(self, cpu_usage=None, active_sessions=None, condition=None, duration=None, start_time=None, end_time=None, session_allow=None, user=None, db=None, clear_time=None, is_keyword=None, max_concurrency=None, retain_sql_rule=None, kill_session_switch=None):
        r"""UpdateAutoSqlLimitingReq

        The model defined in huaweicloud sdk

        :param cpu_usage: **参数解释**：  CPU使用率阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  70-100。  **默认取值**：  不涉及。
        :type cpu_usage: int
        :param active_sessions: **参数解释**：  活跃会话数阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  1-5000。  **默认取值**：  不涉及。
        :type active_sessions: int
        :param condition: **参数解释**：  进行CPU、活跃会话的复合判断条件。  **约束限制**：  不涉及。  **取值范围**：  - or：cpu_usage和active_sessions条件满足任意一种，进行自治限流。 - and：cpu_usage和active_sessions条件均满足时，进行自治限流。 - 空：只使用cpu_usage和active_sessions中的一种条件进行限流检测。  **默认取值**：  空。
        :type condition: str
        :param duration: **参数解释**：  触发限流的异常事件持续时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  2-60。  **默认取值**：  不涉及。
        :type duration: int
        :param start_time: **参数解释**：  限流时间窗起始时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。
        :type start_time: str
        :param end_time: **参数解释**：  限流时间窗结束时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。
        :type end_time: str
        :param session_allow: **参数解释**：  限流期间，允许执行的SQL数量。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  0-5000。  **默认取值**：  不涉及。
        :type session_allow: int
        :param user: **参数解释**：  限流的用户列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。
        :type user: list[str]
        :param db: **参数解释**：  限流的数据库库名列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。
        :type db: list[str]
        :param clear_time: **参数解释**：  每次限流的最大时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  1-1440。  **默认取值**：  不涉及。
        :type clear_time: int
        :param is_keyword: **参数解释**：  自治限流是否使用关键字限流。  **约束限制**：  该功能为白名单功能，如果需要使用，请提交工单申请。  **取值范围**：  - true：自治限流使用关键字限流。 - false：自治限流使用非关键字限流。  **默认取值**：  false。
        :type is_keyword: bool
        :param max_concurrency: **参数解释**：  触发自治限流关键字限流时，单条限流规则限制的SQL并发数。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  0-10000000。  **默认取值**：  不涉及。
        :type max_concurrency: int
        :param retain_sql_rule: **参数解释**：  是否保留已有SQL限流规则。  使用关键字方式限流会开启SQL限流开关，如果当前SQL限流开关状态为关闭，SQL限流规则将被清理。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：保留存量限流规则。 - false：不保留存量限流规则。  **默认取值**：  false。
        :type retain_sql_rule: bool
        :param kill_session_switch: **参数解释**：  使用关键字自治限流，触发限流时是否kill满足规则的已有会话。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：触发限流时kill满足规则的已有会话。 - false：触发限流时不kill满足规则的已有会话。  **默认取值**：  false。
        :type kill_session_switch: bool
        """
        
        

        self._cpu_usage = None
        self._active_sessions = None
        self._condition = None
        self._duration = None
        self._start_time = None
        self._end_time = None
        self._session_allow = None
        self._user = None
        self._db = None
        self._clear_time = None
        self._is_keyword = None
        self._max_concurrency = None
        self._retain_sql_rule = None
        self._kill_session_switch = None
        self.discriminator = None

        if cpu_usage is not None:
            self.cpu_usage = cpu_usage
        if active_sessions is not None:
            self.active_sessions = active_sessions
        if condition is not None:
            self.condition = condition
        self.duration = duration
        self.start_time = start_time
        self.end_time = end_time
        self.session_allow = session_allow
        if user is not None:
            self.user = user
        if db is not None:
            self.db = db
        self.clear_time = clear_time
        if is_keyword is not None:
            self.is_keyword = is_keyword
        if max_concurrency is not None:
            self.max_concurrency = max_concurrency
        if retain_sql_rule is not None:
            self.retain_sql_rule = retain_sql_rule
        if kill_session_switch is not None:
            self.kill_session_switch = kill_session_switch

    @property
    def cpu_usage(self):
        r"""Gets the cpu_usage of this UpdateAutoSqlLimitingReq.

        **参数解释**：  CPU使用率阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  70-100。  **默认取值**：  不涉及。

        :return: The cpu_usage of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._cpu_usage

    @cpu_usage.setter
    def cpu_usage(self, cpu_usage):
        r"""Sets the cpu_usage of this UpdateAutoSqlLimitingReq.

        **参数解释**：  CPU使用率阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  70-100。  **默认取值**：  不涉及。

        :param cpu_usage: The cpu_usage of this UpdateAutoSqlLimitingReq.
        :type cpu_usage: int
        """
        self._cpu_usage = cpu_usage

    @property
    def active_sessions(self):
        r"""Gets the active_sessions of this UpdateAutoSqlLimitingReq.

        **参数解释**：  活跃会话数阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  1-5000。  **默认取值**：  不涉及。

        :return: The active_sessions of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._active_sessions

    @active_sessions.setter
    def active_sessions(self, active_sessions):
        r"""Sets the active_sessions of this UpdateAutoSqlLimitingReq.

        **参数解释**：  活跃会话数阈值。  **约束限制**：  condition参数为空时，cpu_usage与active_sessions参数只能填入一个。  **取值范围**：  1-5000。  **默认取值**：  不涉及。

        :param active_sessions: The active_sessions of this UpdateAutoSqlLimitingReq.
        :type active_sessions: int
        """
        self._active_sessions = active_sessions

    @property
    def condition(self):
        r"""Gets the condition of this UpdateAutoSqlLimitingReq.

        **参数解释**：  进行CPU、活跃会话的复合判断条件。  **约束限制**：  不涉及。  **取值范围**：  - or：cpu_usage和active_sessions条件满足任意一种，进行自治限流。 - and：cpu_usage和active_sessions条件均满足时，进行自治限流。 - 空：只使用cpu_usage和active_sessions中的一种条件进行限流检测。  **默认取值**：  空。

        :return: The condition of this UpdateAutoSqlLimitingReq.
        :rtype: str
        """
        return self._condition

    @condition.setter
    def condition(self, condition):
        r"""Sets the condition of this UpdateAutoSqlLimitingReq.

        **参数解释**：  进行CPU、活跃会话的复合判断条件。  **约束限制**：  不涉及。  **取值范围**：  - or：cpu_usage和active_sessions条件满足任意一种，进行自治限流。 - and：cpu_usage和active_sessions条件均满足时，进行自治限流。 - 空：只使用cpu_usage和active_sessions中的一种条件进行限流检测。  **默认取值**：  空。

        :param condition: The condition of this UpdateAutoSqlLimitingReq.
        :type condition: str
        """
        self._condition = condition

    @property
    def duration(self):
        r"""Gets the duration of this UpdateAutoSqlLimitingReq.

        **参数解释**：  触发限流的异常事件持续时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  2-60。  **默认取值**：  不涉及。

        :return: The duration of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._duration

    @duration.setter
    def duration(self, duration):
        r"""Sets the duration of this UpdateAutoSqlLimitingReq.

        **参数解释**：  触发限流的异常事件持续时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  2-60。  **默认取值**：  不涉及。

        :param duration: The duration of this UpdateAutoSqlLimitingReq.
        :type duration: int
        """
        self._duration = duration

    @property
    def start_time(self):
        r"""Gets the start_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流时间窗起始时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。

        :return: The start_time of this UpdateAutoSqlLimitingReq.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流时间窗起始时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。

        :param start_time: The start_time of this UpdateAutoSqlLimitingReq.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def end_time(self):
        r"""Gets the end_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流时间窗结束时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。

        :return: The end_time of this UpdateAutoSqlLimitingReq.
        :rtype: str
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流时间窗结束时间。  **约束限制**：  不涉及。  **取值范围**：  00:00-23:59。  **默认取值**：  不涉及。

        :param end_time: The end_time of this UpdateAutoSqlLimitingReq.
        :type end_time: str
        """
        self._end_time = end_time

    @property
    def session_allow(self):
        r"""Gets the session_allow of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流期间，允许执行的SQL数量。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  0-5000。  **默认取值**：  不涉及。

        :return: The session_allow of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._session_allow

    @session_allow.setter
    def session_allow(self, session_allow):
        r"""Sets the session_allow of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流期间，允许执行的SQL数量。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  0-5000。  **默认取值**：  不涉及。

        :param session_allow: The session_allow of this UpdateAutoSqlLimitingReq.
        :type session_allow: int
        """
        self._session_allow = session_allow

    @property
    def user(self):
        r"""Gets the user of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流的用户列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。

        :return: The user of this UpdateAutoSqlLimitingReq.
        :rtype: list[str]
        """
        return self._user

    @user.setter
    def user(self, user):
        r"""Sets the user of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流的用户列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。

        :param user: The user of this UpdateAutoSqlLimitingReq.
        :type user: list[str]
        """
        self._user = user

    @property
    def db(self):
        r"""Gets the db of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流的数据库库名列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。

        :return: The db of this UpdateAutoSqlLimitingReq.
        :rtype: list[str]
        """
        return self._db

    @db.setter
    def db(self, db):
        r"""Sets the db of this UpdateAutoSqlLimitingReq.

        **参数解释**：  限流的数据库库名列表。  **约束限制**：  仅当is_keyword不为true时，该参数生效。  **取值范围**：  不涉及。  **默认取值**：  不涉及。

        :param db: The db of this UpdateAutoSqlLimitingReq.
        :type db: list[str]
        """
        self._db = db

    @property
    def clear_time(self):
        r"""Gets the clear_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  每次限流的最大时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  1-1440。  **默认取值**：  不涉及。

        :return: The clear_time of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._clear_time

    @clear_time.setter
    def clear_time(self, clear_time):
        r"""Sets the clear_time of this UpdateAutoSqlLimitingReq.

        **参数解释**：  每次限流的最大时长（分钟）。  **约束限制**：  不涉及。  **取值范围**：  1-1440。  **默认取值**：  不涉及。

        :param clear_time: The clear_time of this UpdateAutoSqlLimitingReq.
        :type clear_time: int
        """
        self._clear_time = clear_time

    @property
    def is_keyword(self):
        r"""Gets the is_keyword of this UpdateAutoSqlLimitingReq.

        **参数解释**：  自治限流是否使用关键字限流。  **约束限制**：  该功能为白名单功能，如果需要使用，请提交工单申请。  **取值范围**：  - true：自治限流使用关键字限流。 - false：自治限流使用非关键字限流。  **默认取值**：  false。

        :return: The is_keyword of this UpdateAutoSqlLimitingReq.
        :rtype: bool
        """
        return self._is_keyword

    @is_keyword.setter
    def is_keyword(self, is_keyword):
        r"""Sets the is_keyword of this UpdateAutoSqlLimitingReq.

        **参数解释**：  自治限流是否使用关键字限流。  **约束限制**：  该功能为白名单功能，如果需要使用，请提交工单申请。  **取值范围**：  - true：自治限流使用关键字限流。 - false：自治限流使用非关键字限流。  **默认取值**：  false。

        :param is_keyword: The is_keyword of this UpdateAutoSqlLimitingReq.
        :type is_keyword: bool
        """
        self._is_keyword = is_keyword

    @property
    def max_concurrency(self):
        r"""Gets the max_concurrency of this UpdateAutoSqlLimitingReq.

        **参数解释**：  触发自治限流关键字限流时，单条限流规则限制的SQL并发数。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  0-10000000。  **默认取值**：  不涉及。

        :return: The max_concurrency of this UpdateAutoSqlLimitingReq.
        :rtype: int
        """
        return self._max_concurrency

    @max_concurrency.setter
    def max_concurrency(self, max_concurrency):
        r"""Sets the max_concurrency of this UpdateAutoSqlLimitingReq.

        **参数解释**：  触发自治限流关键字限流时，单条限流规则限制的SQL并发数。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  0-10000000。  **默认取值**：  不涉及。

        :param max_concurrency: The max_concurrency of this UpdateAutoSqlLimitingReq.
        :type max_concurrency: int
        """
        self._max_concurrency = max_concurrency

    @property
    def retain_sql_rule(self):
        r"""Gets the retain_sql_rule of this UpdateAutoSqlLimitingReq.

        **参数解释**：  是否保留已有SQL限流规则。  使用关键字方式限流会开启SQL限流开关，如果当前SQL限流开关状态为关闭，SQL限流规则将被清理。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：保留存量限流规则。 - false：不保留存量限流规则。  **默认取值**：  false。

        :return: The retain_sql_rule of this UpdateAutoSqlLimitingReq.
        :rtype: bool
        """
        return self._retain_sql_rule

    @retain_sql_rule.setter
    def retain_sql_rule(self, retain_sql_rule):
        r"""Sets the retain_sql_rule of this UpdateAutoSqlLimitingReq.

        **参数解释**：  是否保留已有SQL限流规则。  使用关键字方式限流会开启SQL限流开关，如果当前SQL限流开关状态为关闭，SQL限流规则将被清理。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：保留存量限流规则。 - false：不保留存量限流规则。  **默认取值**：  false。

        :param retain_sql_rule: The retain_sql_rule of this UpdateAutoSqlLimitingReq.
        :type retain_sql_rule: bool
        """
        self._retain_sql_rule = retain_sql_rule

    @property
    def kill_session_switch(self):
        r"""Gets the kill_session_switch of this UpdateAutoSqlLimitingReq.

        **参数解释**：  使用关键字自治限流，触发限流时是否kill满足规则的已有会话。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：触发限流时kill满足规则的已有会话。 - false：触发限流时不kill满足规则的已有会话。  **默认取值**：  false。

        :return: The kill_session_switch of this UpdateAutoSqlLimitingReq.
        :rtype: bool
        """
        return self._kill_session_switch

    @kill_session_switch.setter
    def kill_session_switch(self, kill_session_switch):
        r"""Sets the kill_session_switch of this UpdateAutoSqlLimitingReq.

        **参数解释**：  使用关键字自治限流，触发限流时是否kill满足规则的已有会话。  **约束限制**：  仅当is_keyword为true时，该参数生效。  **取值范围**：  - true：触发限流时kill满足规则的已有会话。 - false：触发限流时不kill满足规则的已有会话。  **默认取值**：  false。

        :param kill_session_switch: The kill_session_switch of this UpdateAutoSqlLimitingReq.
        :type kill_session_switch: bool
        """
        self._kill_session_switch = kill_session_switch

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
        if not isinstance(other, UpdateAutoSqlLimitingReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
