# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BackupDatabaseMapping:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'database_name': 'str',
        'target_database': 'str',
        'objects': 'list[BackupObjectMapping]'
    }

    attribute_map = {
        'database_name': 'database_name',
        'target_database': 'target_database',
        'objects': 'objects'
    }

    def __init__(self, database_name=None, target_database=None, objects=None):
        r"""BackupDatabaseMapping

        The model defined in huaweicloud sdk

        :param database_name: **参数解释**：源数据库名称，恢复时按名称在备份包含的数据库中匹配。 **约束限制**：必选；必须存在于该备份的数据库集合中，否则返回参数错误。 **取值范围**：长度 1-255 个字符，须与备份中的库名完全一致。 **默认取值**：不涉及。
        :type database_name: str
        :param target_database: **参数解释**：恢复后的目标数据库名称，用于恢复时改名。 **约束限制**：可选；为空时沿用源数据库名。 **取值范围**：长度 1-256 个字符，匹配正则 ^[a-zA-Z_][a-zA-Z0-9_~!@#$%^&amp;&lt;&gt;&#x3D;+-]{0,255}$。 **默认取值**：不涉及，缺省使用源数据库名。
        :type target_database: str
        :param objects: **参数解释**：该库内需要恢复的对象映射列表。 **约束限制**：可选；为空表示恢复该库下全部对象，非空时每个对象名必须在备份中存在。 **取值范围**：数组元素个数 0-100000，实际上限受集群配置约束，默认上限为 5000。 **默认取值**：不涉及，未传时恢复整库。
        :type objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupObjectMapping`]
        """
        
        

        self._database_name = None
        self._target_database = None
        self._objects = None
        self.discriminator = None

        self.database_name = database_name
        if target_database is not None:
            self.target_database = target_database
        if objects is not None:
            self.objects = objects

    @property
    def database_name(self):
        r"""Gets the database_name of this BackupDatabaseMapping.

        **参数解释**：源数据库名称，恢复时按名称在备份包含的数据库中匹配。 **约束限制**：必选；必须存在于该备份的数据库集合中，否则返回参数错误。 **取值范围**：长度 1-255 个字符，须与备份中的库名完全一致。 **默认取值**：不涉及。

        :return: The database_name of this BackupDatabaseMapping.
        :rtype: str
        """
        return self._database_name

    @database_name.setter
    def database_name(self, database_name):
        r"""Sets the database_name of this BackupDatabaseMapping.

        **参数解释**：源数据库名称，恢复时按名称在备份包含的数据库中匹配。 **约束限制**：必选；必须存在于该备份的数据库集合中，否则返回参数错误。 **取值范围**：长度 1-255 个字符，须与备份中的库名完全一致。 **默认取值**：不涉及。

        :param database_name: The database_name of this BackupDatabaseMapping.
        :type database_name: str
        """
        self._database_name = database_name

    @property
    def target_database(self):
        r"""Gets the target_database of this BackupDatabaseMapping.

        **参数解释**：恢复后的目标数据库名称，用于恢复时改名。 **约束限制**：可选；为空时沿用源数据库名。 **取值范围**：长度 1-256 个字符，匹配正则 ^[a-zA-Z_][a-zA-Z0-9_~!@#$%^&<>=+-]{0,255}$。 **默认取值**：不涉及，缺省使用源数据库名。

        :return: The target_database of this BackupDatabaseMapping.
        :rtype: str
        """
        return self._target_database

    @target_database.setter
    def target_database(self, target_database):
        r"""Sets the target_database of this BackupDatabaseMapping.

        **参数解释**：恢复后的目标数据库名称，用于恢复时改名。 **约束限制**：可选；为空时沿用源数据库名。 **取值范围**：长度 1-256 个字符，匹配正则 ^[a-zA-Z_][a-zA-Z0-9_~!@#$%^&<>=+-]{0,255}$。 **默认取值**：不涉及，缺省使用源数据库名。

        :param target_database: The target_database of this BackupDatabaseMapping.
        :type target_database: str
        """
        self._target_database = target_database

    @property
    def objects(self):
        r"""Gets the objects of this BackupDatabaseMapping.

        **参数解释**：该库内需要恢复的对象映射列表。 **约束限制**：可选；为空表示恢复该库下全部对象，非空时每个对象名必须在备份中存在。 **取值范围**：数组元素个数 0-100000，实际上限受集群配置约束，默认上限为 5000。 **默认取值**：不涉及，未传时恢复整库。

        :return: The objects of this BackupDatabaseMapping.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupObjectMapping`]
        """
        return self._objects

    @objects.setter
    def objects(self, objects):
        r"""Sets the objects of this BackupDatabaseMapping.

        **参数解释**：该库内需要恢复的对象映射列表。 **约束限制**：可选；为空表示恢复该库下全部对象，非空时每个对象名必须在备份中存在。 **取值范围**：数组元素个数 0-100000，实际上限受集群配置约束，默认上限为 5000。 **默认取值**：不涉及，未传时恢复整库。

        :param objects: The objects of this BackupDatabaseMapping.
        :type objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupObjectMapping`]
        """
        self._objects = objects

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
        if not isinstance(other, BackupDatabaseMapping):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
