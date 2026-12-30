# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteBackupJobRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'job_id': 'str',
        'is_delete_backups': 'bool',
        'x_language': 'str'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'job_id': 'job_id',
        'is_delete_backups': 'is_delete_backups',
        'x_language': 'X-Language'
    }

    def __init__(self, cluster_id=None, job_id=None, is_delete_backups=None, x_language=None):
        r"""DeleteBackupJobRequest

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及
        :type cluster_id: str
        :param job_id: **参数解释**：备份任务ID，同时也是定时任务ID。 **约束限制**：不涉及 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及
        :type job_id: str
        :param is_delete_backups: **参数解释**：是否删除该备份任务创建的备份。 **约束限制**：不涉及 **取值范围**： - true：同时删除该任务已产生的备份 - false：仅删除备份任务配置  **默认取值**：false。
        :type is_delete_backups: bool
        :param x_language: **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。
        :type x_language: str
        """
        
        

        self._cluster_id = None
        self._job_id = None
        self._is_delete_backups = None
        self._x_language = None
        self.discriminator = None

        self.cluster_id = cluster_id
        self.job_id = job_id
        if is_delete_backups is not None:
            self.is_delete_backups = is_delete_backups
        if x_language is not None:
            self.x_language = x_language

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this DeleteBackupJobRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :return: The cluster_id of this DeleteBackupJobRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this DeleteBackupJobRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :param cluster_id: The cluster_id of this DeleteBackupJobRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def job_id(self):
        r"""Gets the job_id of this DeleteBackupJobRequest.

        **参数解释**：备份任务ID，同时也是定时任务ID。 **约束限制**：不涉及 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :return: The job_id of this DeleteBackupJobRequest.
        :rtype: str
        """
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        r"""Sets the job_id of this DeleteBackupJobRequest.

        **参数解释**：备份任务ID，同时也是定时任务ID。 **约束限制**：不涉及 **取值范围**：由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :param job_id: The job_id of this DeleteBackupJobRequest.
        :type job_id: str
        """
        self._job_id = job_id

    @property
    def is_delete_backups(self):
        r"""Gets the is_delete_backups of this DeleteBackupJobRequest.

        **参数解释**：是否删除该备份任务创建的备份。 **约束限制**：不涉及 **取值范围**： - true：同时删除该任务已产生的备份 - false：仅删除备份任务配置  **默认取值**：false。

        :return: The is_delete_backups of this DeleteBackupJobRequest.
        :rtype: bool
        """
        return self._is_delete_backups

    @is_delete_backups.setter
    def is_delete_backups(self, is_delete_backups):
        r"""Sets the is_delete_backups of this DeleteBackupJobRequest.

        **参数解释**：是否删除该备份任务创建的备份。 **约束限制**：不涉及 **取值范围**： - true：同时删除该任务已产生的备份 - false：仅删除备份任务配置  **默认取值**：false。

        :param is_delete_backups: The is_delete_backups of this DeleteBackupJobRequest.
        :type is_delete_backups: bool
        """
        self._is_delete_backups = is_delete_backups

    @property
    def x_language(self):
        r"""Gets the x_language of this DeleteBackupJobRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :return: The x_language of this DeleteBackupJobRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this DeleteBackupJobRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :param x_language: The x_language of this DeleteBackupJobRequest.
        :type x_language: str
        """
        self._x_language = x_language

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
        if not isinstance(other, DeleteBackupJobRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
