# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateBackupJobRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'job_name': 'str',
        'database_objects': 'list[BackupDatabaseObject]',
        'start_time': 'str',
        'interval_days': 'int',
        'retention_count': 'int',
        'is_enabled': 'bool',
        'description': 'str'
    }

    attribute_map = {
        'type': 'type',
        'job_name': 'job_name',
        'database_objects': 'database_objects',
        'start_time': 'start_time',
        'interval_days': 'interval_days',
        'retention_count': 'retention_count',
        'is_enabled': 'is_enabled',
        'description': 'description'
    }

    def __init__(self, type=None, job_name=None, database_objects=None, start_time=None, interval_days=None, retention_count=None, is_enabled=None, description=None):
        r"""CreateBackupJobRequestBody

        The model defined in huaweicloud sdk

        :param type: **参数解释**：任务类型。 **约束限制**：必选。 - SCHEDULED 时 start_time、interval_days、retention_count 必填； - ONE_TIME 提交后立即执行一次备份。 **取值范围**：SCHEDULED、ONE_TIME。 **默认取值**：不涉及。
        :type type: str
        :param job_name: **参数解释**：任务名称。 **约束限制**：必填，不允许空白；单次备份会用它作为备份名称。 **取值范围**：长度 1-128 个字符，只允许字母、数字、中文与 _ - .。 **默认取值**：不涉及。
        :type job_name: str
        :param database_objects: **参数解释**：要备份的数据库与对象列表。 **约束限制**：可选。不传表示集群级备份；只列库不带对象表示库级备份；带对象表示表级备份。 库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省按集群级备份。
        :type database_objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        :param start_time: **参数解释**：备份任务的首次执行时间，精确到秒。 **约束限制**：任务类型为 SCHEDULED 时必填，ONE_TIME 时可省略。 **取值范围**：yyyy-MM-ddTHH:mm:ss， - 可带时区后缀 Z 或 ±HH:mm， - 建议带时区， - 例如 2026-11-19T10:00:00+08:00（北京时间 10 点）。 不带时区时按 UTC 解释，例如 2026-11-19T02:00:00 等于北京时间 2026-11-19T10:00:00。 **默认取值**：不涉及。
        :type start_time: str
        :param interval_days: **参数解释**：执行间隔天数。 **约束限制**：SCHEDULED 必填且必须大于 0。 **取值范围**：1-999。 **默认取值**：不涉及。
        :type interval_days: int
        :param retention_count: **参数解释**：备份保留数量。 **约束限制**：SCHEDULED 必填；仅对该任务生成的备份生效。 **取值范围**：1-100。 **默认取值**：不涉及。
        :type retention_count: int
        :param is_enabled: **参数解释**：任务是否启用。 **约束限制**：可选。true 按计划执行，false 暂停执行；更新时不传则保留原值。 **取值范围**：true、false。 **默认取值**：不涉及。
        :type is_enabled: bool
        :param description: **参数解释**：任务描述。 **约束限制**：可选。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。
        :type description: str
        """
        
        

        self._type = None
        self._job_name = None
        self._database_objects = None
        self._start_time = None
        self._interval_days = None
        self._retention_count = None
        self._is_enabled = None
        self._description = None
        self.discriminator = None

        self.type = type
        self.job_name = job_name
        if database_objects is not None:
            self.database_objects = database_objects
        if start_time is not None:
            self.start_time = start_time
        if interval_days is not None:
            self.interval_days = interval_days
        if retention_count is not None:
            self.retention_count = retention_count
        if is_enabled is not None:
            self.is_enabled = is_enabled
        if description is not None:
            self.description = description

    @property
    def type(self):
        r"""Gets the type of this CreateBackupJobRequestBody.

        **参数解释**：任务类型。 **约束限制**：必选。 - SCHEDULED 时 start_time、interval_days、retention_count 必填； - ONE_TIME 提交后立即执行一次备份。 **取值范围**：SCHEDULED、ONE_TIME。 **默认取值**：不涉及。

        :return: The type of this CreateBackupJobRequestBody.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this CreateBackupJobRequestBody.

        **参数解释**：任务类型。 **约束限制**：必选。 - SCHEDULED 时 start_time、interval_days、retention_count 必填； - ONE_TIME 提交后立即执行一次备份。 **取值范围**：SCHEDULED、ONE_TIME。 **默认取值**：不涉及。

        :param type: The type of this CreateBackupJobRequestBody.
        :type type: str
        """
        self._type = type

    @property
    def job_name(self):
        r"""Gets the job_name of this CreateBackupJobRequestBody.

        **参数解释**：任务名称。 **约束限制**：必填，不允许空白；单次备份会用它作为备份名称。 **取值范围**：长度 1-128 个字符，只允许字母、数字、中文与 _ - .。 **默认取值**：不涉及。

        :return: The job_name of this CreateBackupJobRequestBody.
        :rtype: str
        """
        return self._job_name

    @job_name.setter
    def job_name(self, job_name):
        r"""Sets the job_name of this CreateBackupJobRequestBody.

        **参数解释**：任务名称。 **约束限制**：必填，不允许空白；单次备份会用它作为备份名称。 **取值范围**：长度 1-128 个字符，只允许字母、数字、中文与 _ - .。 **默认取值**：不涉及。

        :param job_name: The job_name of this CreateBackupJobRequestBody.
        :type job_name: str
        """
        self._job_name = job_name

    @property
    def database_objects(self):
        r"""Gets the database_objects of this CreateBackupJobRequestBody.

        **参数解释**：要备份的数据库与对象列表。 **约束限制**：可选。不传表示集群级备份；只列库不带对象表示库级备份；带对象表示表级备份。 库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省按集群级备份。

        :return: The database_objects of this CreateBackupJobRequestBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        """
        return self._database_objects

    @database_objects.setter
    def database_objects(self, database_objects):
        r"""Sets the database_objects of this CreateBackupJobRequestBody.

        **参数解释**：要备份的数据库与对象列表。 **约束限制**：可选。不传表示集群级备份；只列库不带对象表示库级备份；带对象表示表级备份。 库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省按集群级备份。

        :param database_objects: The database_objects of this CreateBackupJobRequestBody.
        :type database_objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseObject`]
        """
        self._database_objects = database_objects

    @property
    def start_time(self):
        r"""Gets the start_time of this CreateBackupJobRequestBody.

        **参数解释**：备份任务的首次执行时间，精确到秒。 **约束限制**：任务类型为 SCHEDULED 时必填，ONE_TIME 时可省略。 **取值范围**：yyyy-MM-ddTHH:mm:ss， - 可带时区后缀 Z 或 ±HH:mm， - 建议带时区， - 例如 2026-11-19T10:00:00+08:00（北京时间 10 点）。 不带时区时按 UTC 解释，例如 2026-11-19T02:00:00 等于北京时间 2026-11-19T10:00:00。 **默认取值**：不涉及。

        :return: The start_time of this CreateBackupJobRequestBody.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this CreateBackupJobRequestBody.

        **参数解释**：备份任务的首次执行时间，精确到秒。 **约束限制**：任务类型为 SCHEDULED 时必填，ONE_TIME 时可省略。 **取值范围**：yyyy-MM-ddTHH:mm:ss， - 可带时区后缀 Z 或 ±HH:mm， - 建议带时区， - 例如 2026-11-19T10:00:00+08:00（北京时间 10 点）。 不带时区时按 UTC 解释，例如 2026-11-19T02:00:00 等于北京时间 2026-11-19T10:00:00。 **默认取值**：不涉及。

        :param start_time: The start_time of this CreateBackupJobRequestBody.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def interval_days(self):
        r"""Gets the interval_days of this CreateBackupJobRequestBody.

        **参数解释**：执行间隔天数。 **约束限制**：SCHEDULED 必填且必须大于 0。 **取值范围**：1-999。 **默认取值**：不涉及。

        :return: The interval_days of this CreateBackupJobRequestBody.
        :rtype: int
        """
        return self._interval_days

    @interval_days.setter
    def interval_days(self, interval_days):
        r"""Sets the interval_days of this CreateBackupJobRequestBody.

        **参数解释**：执行间隔天数。 **约束限制**：SCHEDULED 必填且必须大于 0。 **取值范围**：1-999。 **默认取值**：不涉及。

        :param interval_days: The interval_days of this CreateBackupJobRequestBody.
        :type interval_days: int
        """
        self._interval_days = interval_days

    @property
    def retention_count(self):
        r"""Gets the retention_count of this CreateBackupJobRequestBody.

        **参数解释**：备份保留数量。 **约束限制**：SCHEDULED 必填；仅对该任务生成的备份生效。 **取值范围**：1-100。 **默认取值**：不涉及。

        :return: The retention_count of this CreateBackupJobRequestBody.
        :rtype: int
        """
        return self._retention_count

    @retention_count.setter
    def retention_count(self, retention_count):
        r"""Sets the retention_count of this CreateBackupJobRequestBody.

        **参数解释**：备份保留数量。 **约束限制**：SCHEDULED 必填；仅对该任务生成的备份生效。 **取值范围**：1-100。 **默认取值**：不涉及。

        :param retention_count: The retention_count of this CreateBackupJobRequestBody.
        :type retention_count: int
        """
        self._retention_count = retention_count

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this CreateBackupJobRequestBody.

        **参数解释**：任务是否启用。 **约束限制**：可选。true 按计划执行，false 暂停执行；更新时不传则保留原值。 **取值范围**：true、false。 **默认取值**：不涉及。

        :return: The is_enabled of this CreateBackupJobRequestBody.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this CreateBackupJobRequestBody.

        **参数解释**：任务是否启用。 **约束限制**：可选。true 按计划执行，false 暂停执行；更新时不传则保留原值。 **取值范围**：true、false。 **默认取值**：不涉及。

        :param is_enabled: The is_enabled of this CreateBackupJobRequestBody.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def description(self):
        r"""Gets the description of this CreateBackupJobRequestBody.

        **参数解释**：任务描述。 **约束限制**：可选。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。

        :return: The description of this CreateBackupJobRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateBackupJobRequestBody.

        **参数解释**：任务描述。 **约束限制**：可选。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。

        :param description: The description of this CreateBackupJobRequestBody.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, CreateBackupJobRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
