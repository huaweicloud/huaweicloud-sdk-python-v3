# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BackupInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'backup_id': 'str',
        'backup_name': 'str',
        'description': 'str',
        'backup_status': 'str',
        'backup_size': 'int',
        'create_time': 'str',
        'end_time': 'str',
        'backup_source': 'str',
        'task_id': 'str'
    }

    attribute_map = {
        'backup_id': 'backup_id',
        'backup_name': 'backup_name',
        'description': 'description',
        'backup_status': 'backup_status',
        'backup_size': 'backup_size',
        'create_time': 'create_time',
        'end_time': 'end_time',
        'backup_source': 'backup_source',
        'task_id': 'task_id'
    }

    def __init__(self, backup_id=None, backup_name=None, description=None, backup_status=None, backup_size=None, create_time=None, end_time=None, backup_source=None, task_id=None):
        r"""BackupInfo

        The model defined in huaweicloud sdk

        :param backup_id: **参数解释**：备份ID，取自查询备份列表接口返回的 backup_list[].backup_id。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type backup_id: str
        :param backup_name: **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。
        :type backup_name: str
        :param description: **参数解释**：备份描述。 **约束限制**：不涉及。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。
        :type description: str
        :param backup_status: **参数解释**：备份状态。 **约束限制**：不涉及。 **取值范围**：BACKUPING（备份中）、AVAILABLE（已就绪）、UNAVAILABLE（不可用）。 **默认取值**：创建备份时写入 BACKUPING。
        :type backup_status: str
        :param backup_size: **参数解释**：备份占用大小，单位字节。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数，由各备份对象大小累加得出。 **默认取值**：不涉及，非 AVAILABLE 状态不返回。
        :type backup_size: int
        :param create_time: **参数解释**：备份创建时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。
        :type create_time: str
        :param end_time: **参数解释**：备份完成时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，备份未完成时不返回该字段。
        :type end_time: str
        :param backup_source: **参数解释**：备份来源。 **约束限制**：不涉及。 **取值范围**：AUTO、MANUAL。 **默认取值**：不涉及。
        :type backup_source: str
        :param task_id: **参数解释**：关联的备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type task_id: str
        """
        
        

        self._backup_id = None
        self._backup_name = None
        self._description = None
        self._backup_status = None
        self._backup_size = None
        self._create_time = None
        self._end_time = None
        self._backup_source = None
        self._task_id = None
        self.discriminator = None

        self.backup_id = backup_id
        self.backup_name = backup_name
        if description is not None:
            self.description = description
        self.backup_status = backup_status
        if backup_size is not None:
            self.backup_size = backup_size
        self.create_time = create_time
        if end_time is not None:
            self.end_time = end_time
        if backup_source is not None:
            self.backup_source = backup_source
        if task_id is not None:
            self.task_id = task_id

    @property
    def backup_id(self):
        r"""Gets the backup_id of this BackupInfo.

        **参数解释**：备份ID，取自查询备份列表接口返回的 backup_list[].backup_id。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The backup_id of this BackupInfo.
        :rtype: str
        """
        return self._backup_id

    @backup_id.setter
    def backup_id(self, backup_id):
        r"""Sets the backup_id of this BackupInfo.

        **参数解释**：备份ID，取自查询备份列表接口返回的 backup_list[].backup_id。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param backup_id: The backup_id of this BackupInfo.
        :type backup_id: str
        """
        self._backup_id = backup_id

    @property
    def backup_name(self):
        r"""Gets the backup_name of this BackupInfo.

        **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :return: The backup_name of this BackupInfo.
        :rtype: str
        """
        return self._backup_name

    @backup_name.setter
    def backup_name(self, backup_name):
        r"""Sets the backup_name of this BackupInfo.

        **参数解释**：备份名称。 **约束限制**：不涉及。 **取值范围**：长度 1-128 个字符。 **默认取值**：不涉及。

        :param backup_name: The backup_name of this BackupInfo.
        :type backup_name: str
        """
        self._backup_name = backup_name

    @property
    def description(self):
        r"""Gets the description of this BackupInfo.

        **参数解释**：备份描述。 **约束限制**：不涉及。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。

        :return: The description of this BackupInfo.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this BackupInfo.

        **参数解释**：备份描述。 **约束限制**：不涉及。 **取值范围**：长度 0-255 个字符。 **默认取值**：不涉及。

        :param description: The description of this BackupInfo.
        :type description: str
        """
        self._description = description

    @property
    def backup_status(self):
        r"""Gets the backup_status of this BackupInfo.

        **参数解释**：备份状态。 **约束限制**：不涉及。 **取值范围**：BACKUPING（备份中）、AVAILABLE（已就绪）、UNAVAILABLE（不可用）。 **默认取值**：创建备份时写入 BACKUPING。

        :return: The backup_status of this BackupInfo.
        :rtype: str
        """
        return self._backup_status

    @backup_status.setter
    def backup_status(self, backup_status):
        r"""Sets the backup_status of this BackupInfo.

        **参数解释**：备份状态。 **约束限制**：不涉及。 **取值范围**：BACKUPING（备份中）、AVAILABLE（已就绪）、UNAVAILABLE（不可用）。 **默认取值**：创建备份时写入 BACKUPING。

        :param backup_status: The backup_status of this BackupInfo.
        :type backup_status: str
        """
        self._backup_status = backup_status

    @property
    def backup_size(self):
        r"""Gets the backup_size of this BackupInfo.

        **参数解释**：备份占用大小，单位字节。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数，由各备份对象大小累加得出。 **默认取值**：不涉及，非 AVAILABLE 状态不返回。

        :return: The backup_size of this BackupInfo.
        :rtype: int
        """
        return self._backup_size

    @backup_size.setter
    def backup_size(self, backup_size):
        r"""Sets the backup_size of this BackupInfo.

        **参数解释**：备份占用大小，单位字节。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数，由各备份对象大小累加得出。 **默认取值**：不涉及，非 AVAILABLE 状态不返回。

        :param backup_size: The backup_size of this BackupInfo.
        :type backup_size: int
        """
        self._backup_size = backup_size

    @property
    def create_time(self):
        r"""Gets the create_time of this BackupInfo.

        **参数解释**：备份创建时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。

        :return: The create_time of this BackupInfo.
        :rtype: str
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this BackupInfo.

        **参数解释**：备份创建时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及。

        :param create_time: The create_time of this BackupInfo.
        :type create_time: str
        """
        self._create_time = create_time

    @property
    def end_time(self):
        r"""Gets the end_time of this BackupInfo.

        **参数解释**：备份完成时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，备份未完成时不返回该字段。

        :return: The end_time of this BackupInfo.
        :rtype: str
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this BackupInfo.

        **参数解释**：备份完成时间。 **约束限制**：不涉及。 **取值范围**：符合 date-time 格式的 UTC 时间。 **默认取值**：不涉及，备份未完成时不返回该字段。

        :param end_time: The end_time of this BackupInfo.
        :type end_time: str
        """
        self._end_time = end_time

    @property
    def backup_source(self):
        r"""Gets the backup_source of this BackupInfo.

        **参数解释**：备份来源。 **约束限制**：不涉及。 **取值范围**：AUTO、MANUAL。 **默认取值**：不涉及。

        :return: The backup_source of this BackupInfo.
        :rtype: str
        """
        return self._backup_source

    @backup_source.setter
    def backup_source(self, backup_source):
        r"""Sets the backup_source of this BackupInfo.

        **参数解释**：备份来源。 **约束限制**：不涉及。 **取值范围**：AUTO、MANUAL。 **默认取值**：不涉及。

        :param backup_source: The backup_source of this BackupInfo.
        :type backup_source: str
        """
        self._backup_source = backup_source

    @property
    def task_id(self):
        r"""Gets the task_id of this BackupInfo.

        **参数解释**：关联的备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The task_id of this BackupInfo.
        :rtype: str
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this BackupInfo.

        **参数解释**：关联的备份任务ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param task_id: The task_id of this BackupInfo.
        :type task_id: str
        """
        self._task_id = task_id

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
        if not isinstance(other, BackupInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
