# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListBackupRestoreTasksResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total_count': 'int',
        'tasks': 'list[BackupRestoreTask]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'total_count': 'total_count',
        'tasks': 'tasks',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, total_count=None, tasks=None, x_request_id=None):
        r"""ListBackupRestoreTasksResponse

        The model defined in huaweicloud sdk

        :param total_count: **参数解释**：备份恢复任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。
        :type total_count: int
        :param tasks: **参数解释**：备份恢复任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。
        :type tasks: list[:class:`huaweicloudsdkcloudtable.v3.BackupRestoreTask`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._total_count = None
        self._tasks = None
        self._x_request_id = None
        self.discriminator = None

        if total_count is not None:
            self.total_count = total_count
        if tasks is not None:
            self.tasks = tasks
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def total_count(self):
        r"""Gets the total_count of this ListBackupRestoreTasksResponse.

        **参数解释**：备份恢复任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。

        :return: The total_count of this ListBackupRestoreTasksResponse.
        :rtype: int
        """
        return self._total_count

    @total_count.setter
    def total_count(self, total_count):
        r"""Sets the total_count of this ListBackupRestoreTasksResponse.

        **参数解释**：备份恢复任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。

        :param total_count: The total_count of this ListBackupRestoreTasksResponse.
        :type total_count: int
        """
        self._total_count = total_count

    @property
    def tasks(self):
        r"""Gets the tasks of this ListBackupRestoreTasksResponse.

        **参数解释**：备份恢复任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :return: The tasks of this ListBackupRestoreTasksResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupRestoreTask`]
        """
        return self._tasks

    @tasks.setter
    def tasks(self, tasks):
        r"""Sets the tasks of this ListBackupRestoreTasksResponse.

        **参数解释**：备份恢复任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :param tasks: The tasks of this ListBackupRestoreTasksResponse.
        :type tasks: list[:class:`huaweicloudsdkcloudtable.v3.BackupRestoreTask`]
        """
        self._tasks = tasks

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListBackupRestoreTasksResponse.

        :return: The x_request_id of this ListBackupRestoreTasksResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListBackupRestoreTasksResponse.

        :param x_request_id: The x_request_id of this ListBackupRestoreTasksResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListBackupRestoreTasksResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListBackupRestoreTasksResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
