# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RestoreBackupRequestBody:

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
        'database_mappings': 'list[BackupDatabaseMapping]'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'database_mappings': 'database_mappings'
    }

    def __init__(self, cluster_id=None, database_mappings=None):
        r"""RestoreBackupRequestBody

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**：恢复的目标集群ID。 **约束限制**：可选。不传时恢复到路径参数指定的集群；传入其他集群时，目标集群须处于 ACTIVE 状态、引擎与版本同备份一致，且调用方须具备该集群的操作权限。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，缺省为路径参数中的集群。
        :type cluster_id: str
        :param database_mappings: **参数解释**：库表恢复映射列表。 **约束限制**：可选。不传时按备份内的库表全量恢复；传入时每个源库必须在备份中存在，每个源表必须在该库的备份对象中存在； 一次恢复的库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省恢复备份内的全部库表。
        :type database_mappings: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        """
        
        

        self._cluster_id = None
        self._database_mappings = None
        self.discriminator = None

        if cluster_id is not None:
            self.cluster_id = cluster_id
        if database_mappings is not None:
            self.database_mappings = database_mappings

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this RestoreBackupRequestBody.

        **参数解释**：恢复的目标集群ID。 **约束限制**：可选。不传时恢复到路径参数指定的集群；传入其他集群时，目标集群须处于 ACTIVE 状态、引擎与版本同备份一致，且调用方须具备该集群的操作权限。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，缺省为路径参数中的集群。

        :return: The cluster_id of this RestoreBackupRequestBody.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this RestoreBackupRequestBody.

        **参数解释**：恢复的目标集群ID。 **约束限制**：可选。不传时恢复到路径参数指定的集群；传入其他集群时，目标集群须处于 ACTIVE 状态、引擎与版本同备份一致，且调用方须具备该集群的操作权限。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，缺省为路径参数中的集群。

        :param cluster_id: The cluster_id of this RestoreBackupRequestBody.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def database_mappings(self):
        r"""Gets the database_mappings of this RestoreBackupRequestBody.

        **参数解释**：库表恢复映射列表。 **约束限制**：可选。不传时按备份内的库表全量恢复；传入时每个源库必须在备份中存在，每个源表必须在该库的备份对象中存在； 一次恢复的库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省恢复备份内的全部库表。

        :return: The database_mappings of this RestoreBackupRequestBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        """
        return self._database_mappings

    @database_mappings.setter
    def database_mappings(self, database_mappings):
        r"""Sets the database_mappings of this RestoreBackupRequestBody.

        **参数解释**：库表恢复映射列表。 **约束限制**：可选。不传时按备份内的库表全量恢复；传入时每个源库必须在备份中存在，每个源表必须在该库的备份对象中存在； 一次恢复的库数、单库表数分别受集群配置 backupMaxDatabasesSize（默认 2000）与 backupMaxTablesSize（默认 5000）约束。 **取值范围**：数组元素个数 0-2000。 **默认取值**：不涉及，缺省恢复备份内的全部库表。

        :param database_mappings: The database_mappings of this RestoreBackupRequestBody.
        :type database_mappings: list[:class:`huaweicloudsdkcloudtable.v3.BackupDatabaseMapping`]
        """
        self._database_mappings = database_mappings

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
        if not isinstance(other, RestoreBackupRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
