# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListBackupJobsResponse(SdkResponse):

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
        'backup_jobs': 'list[BackupJob]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'total_count': 'total_count',
        'backup_jobs': 'backup_jobs',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, total_count=None, backup_jobs=None, x_request_id=None):
        r"""ListBackupJobsResponse

        The model defined in huaweicloud sdk

        :param total_count: **参数解释**：备份任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。
        :type total_count: int
        :param backup_jobs: **参数解释**：备份任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。
        :type backup_jobs: list[:class:`huaweicloudsdkcloudtable.v3.BackupJob`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._total_count = None
        self._backup_jobs = None
        self._x_request_id = None
        self.discriminator = None

        if total_count is not None:
            self.total_count = total_count
        if backup_jobs is not None:
            self.backup_jobs = backup_jobs
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def total_count(self):
        r"""Gets the total_count of this ListBackupJobsResponse.

        **参数解释**：备份任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。

        :return: The total_count of this ListBackupJobsResponse.
        :rtype: int
        """
        return self._total_count

    @total_count.setter
    def total_count(self, total_count):
        r"""Sets the total_count of this ListBackupJobsResponse.

        **参数解释**：备份任务总数。 **约束限制**：不涉及。 **取值范围**：大于等于 0 的整数。 **默认取值**：不涉及。

        :param total_count: The total_count of this ListBackupJobsResponse.
        :type total_count: int
        """
        self._total_count = total_count

    @property
    def backup_jobs(self):
        r"""Gets the backup_jobs of this ListBackupJobsResponse.

        **参数解释**：备份任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :return: The backup_jobs of this ListBackupJobsResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupJob`]
        """
        return self._backup_jobs

    @backup_jobs.setter
    def backup_jobs(self, backup_jobs):
        r"""Sets the backup_jobs of this ListBackupJobsResponse.

        **参数解释**：备份任务列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :param backup_jobs: The backup_jobs of this ListBackupJobsResponse.
        :type backup_jobs: list[:class:`huaweicloudsdkcloudtable.v3.BackupJob`]
        """
        self._backup_jobs = backup_jobs

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListBackupJobsResponse.

        :return: The x_request_id of this ListBackupJobsResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListBackupJobsResponse.

        :param x_request_id: The x_request_id of this ListBackupJobsResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListBackupJobsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListBackupJobsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
